from typing import List
from src.domain.entities import Mahasiswa
from src.domain.repository_interface import MahasiswaRepositoryInterface


class MahasiswaUseCase:
    def __init__(self, repository: MahasiswaRepositoryInterface):
        self.repository = repository

    def get_all_mahasiswa(self) -> List[Mahasiswa]:
        return self.repository.get_all()

    def tambah_mahasiswa(self, nim: str, nama: str, jurusan: str, ipk_str: str) -> bool:
        mahasiswa = self._validasi_input(nim, nama, jurusan, ipk_str)
        return self.repository.create(mahasiswa)

    def ubah_mahasiswa(self, nim: str, nama: str, jurusan: str, ipk_str: str) -> bool:
        mahasiswa = self._validasi_input(nim, nama, jurusan, ipk_str)
        return self.repository.update(nim, mahasiswa)

    def hapus_mahasiswa(self, nim: str) -> bool:
        if not nim or not nim.strip():
            raise ValueError("Pilih data mahasiswa yang akan dihapus terlebih dahulu!")
        return self.repository.delete(nim.strip())

    def _validasi_input(self, nim: str, nama: str, jurusan: str, ipk_str: str) -> Mahasiswa:
        if not nim.strip() or not nama.strip() or not jurusan.strip() or not ipk_str.strip():
            raise ValueError("Semua kolom (NIM, Nama, Jurusan, IPK) wajib diisi!")

        try:
            ipk = float(ipk_str.replace(",", "."))
            if not (0.0 <= ipk <= 4.0):
                raise ValueError("IPK harus berada di antara 0.00 hingga 4.00!")
        except ValueError as e:
            if "could not convert" in str(e):
                raise ValueError("IPK harus berupa angka (contoh: 3.75)!")
            raise e

        return Mahasiswa(
            nim=nim.strip(),
            nama=nama.strip(),
            jurusan=jurusan.strip(),
            ipk=round(ipk, 2),
        )