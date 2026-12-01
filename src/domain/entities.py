from dataclasses import dataclass


@dataclass
class Mahasiswa:
    nim: str
    nama: str
    jurusan: str
    ipk: float