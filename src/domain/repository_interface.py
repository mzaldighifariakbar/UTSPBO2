from abc import ABC, abstractmethod
from typing import List
from src.domain.entities import Mahasiswa


class MahasiswaRepositoryInterface(ABC):
    @abstractmethod
    def get_all(self) -> List[Mahasiswa]:
        pass

    @abstractmethod
    def create(self, mahasiswa: Mahasiswa) -> bool:
        pass

    @abstractmethod
    def update(self, nim: str, mahasiswa: Mahasiswa) -> bool:
        pass

    @abstractmethod
    def delete(self, nim: str) -> bool:
        pass