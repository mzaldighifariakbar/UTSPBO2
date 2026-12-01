from typing import List
import requests
from src.domain.entities import Mahasiswa
from src.domain.repository_interface import MahasiswaRepositoryInterface


class ApiMahasiswaRepository(MahasiswaRepositoryInterface):
    def __init__(self, endpoint_url: str):
        self.endpoint_url = endpoint_url.rstrip("/")

    def get_all(self) -> List[Mahasiswa]:
        response = requests.get(self.endpoint_url, timeout=10)
        if response.status_code == 404:
            return []
        response.raise_for_status()
        items = response.json()
        return [
            Mahasiswa(
                nim=str(item.get("nim", "")),
                nama=str(item.get("nama", "")),
                jurusan=str(item.get("jurusan", "")),
                ipk=float(item.get("ipk", 0.0) or 0.0),
            )
            for item in items
        ]

    def create(self, mahasiswa: Mahasiswa) -> bool:
        existing = self.get_all()
        if any(m.nim == mahasiswa.nim for m in existing):
            raise ValueError("NIM sudah terdaftar!")

        payload = {
            "nim": mahasiswa.nim,
            "nama": mahasiswa.nama,
            "jurusan": mahasiswa.jurusan,
            "ipk": mahasiswa.ipk,
        }
        response = requests.post(self.endpoint_url, json=payload, timeout=10)
        response.raise_for_status()
        return True

    def update(self, nim: str, mahasiswa: Mahasiswa) -> bool:
        response_get = requests.get(self.endpoint_url, timeout=10)
        response_get.raise_for_status()
        records = response_get.json()

        target = next((r for r in records if str(r.get("nim")) == str(nim)), None)
        if not target:
            raise ValueError("Data mahasiswa dengan NIM tersebut tidak ditemukan.")

        record_id = target["id"]
        payload = {
            "nim": mahasiswa.nim,
            "nama": mahasiswa.nama,
            "jurusan": mahasiswa.jurusan,
            "ipk": mahasiswa.ipk,
        }
        response = requests.put(f"{self.endpoint_url}/{record_id}", json=payload, timeout=10)
        response.raise_for_status()
        return True

    def delete(self, nim: str) -> bool:
        response_get = requests.get(self.endpoint_url, timeout=10)
        response_get.raise_for_status()
        records = response_get.json()

        target = next((r for r in records if str(r.get("nim")) == str(nim)), None)
        if not target:
            raise ValueError("Data mahasiswa dengan NIM tersebut tidak ditemukan.")

        record_id = target["id"]
        response = requests.delete(f"{self.endpoint_url}/{record_id}", timeout=10)
        response.raise_for_status()
        return True