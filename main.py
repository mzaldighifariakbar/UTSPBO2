import customtkinter as ctk
from src.infrastructure.api_repository import ApiMahasiswaRepository
from src.usecases.mahasiswa_usecase import MahasiswaUseCase
from src.presentation.main_window import MainWindow


def main():
    endpoint_url = "https://6b0a4b92ad1cde812113c34b.mockapi.io/mahasiswa_pbo"

    repository = ApiMahasiswaRepository(endpoint_url=endpoint_url)
    usecase = MahasiswaUseCase(repository=repository)

    root = ctk.CTk()
    app = MainWindow(root=root, usecase=usecase)
    root.mainloop()


if __name__ == "__main__":
    main()