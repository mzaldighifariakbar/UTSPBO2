import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from src.usecases.mahasiswa_usecase import MahasiswaUseCase


ctk.set_appearance_mode("dark")


class MainWindow:
    # Palet warna gaya frosted glass gelap
    BG_WINDOW = "#0B1020"
    GLASS_CARD = "#141D33"
    GLASS_INPUT = "#1B2742"
    BORDER_GLASS = "#2D3F66"
    TEXT_PRIMARY = "#F1F5F9"
    TEXT_MUTED = "#94A3B8"
    ACCENT = "#38BDF8"
    ACCENT_HOVER = "#0284C7"
    DANGER = "#EF4444"
    DANGER_HOVER = "#DC2626"
    SUCCESS = "#10B981"
    SUCCESS_HOVER = "#059669"

    def __init__(self, root: ctk.CTk, usecase: MahasiswaUseCase):
        self.root = root
        self.usecase = usecase
        self.root.title("CRUD Data Mahasiswa • Glass UI")
        self.root.geometry("820x580")
        self.root.minsize(760, 540)
        self.root.configure(fg_color=self.BG_WINDOW)

        # Transparansi halus (0.96 agar teks & tabel tetap tajam dan mudah dibaca)
        try:
            self.root.attributes("-alpha", 0.96)
        except tk.TclError:
            pass

        self._setup_table_style()
        self._setup_ui()
        self.load_data()

    def _setup_table_style(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Glass.Treeview",
            background="#10182B",
            foreground=self.TEXT_PRIMARY,
            fieldbackground="#10182B",
            borderwidth=0,
            rowheight=32,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Glass.Treeview.Heading",
            background="#1A2642",
            foreground=self.ACCENT,
            borderwidth=0,
            relief="flat",
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Glass.Treeview",
            background=[("selected", "#1E3A5F")],
            foreground=[("selected", "#FFFFFF")],
        )
        style.map(
            "Glass.Treeview.Heading",
            background=[("active", "#233357")],
        )

    def _setup_ui(self):
        # Header Glass
        header = ctk.CTkFrame(
            self.root,
            fg_color=self.GLASS_CARD,
            corner_radius=16,
            border_width=1,
            border_color=self.BORDER_GLASS,
        )
        header.pack(fill="x", padx=18, pady=(16, 10))

        ctk.CTkLabel(
            header,
            text="Data Mahasiswa",
            font=("Segoe UI", 20, "bold"),
            text_color=self.TEXT_PRIMARY,
        ).pack(anchor="w", padx=18, pady=(12, 2))

        ctk.CTkLabel(
            header,
            text="Clean Architecture • REST API MockAPI",
            font=("Segoe UI", 12),
            text_color=self.TEXT_MUTED,
        ).pack(anchor="w", padx=18, pady=(0, 12))

        # Kartu Form Glass
        form_card = ctk.CTkFrame(
            self.root,
            fg_color=self.GLASS_CARD,
            corner_radius=16,
            border_width=1,
            border_color=self.BORDER_GLASS,
        )
        form_card.pack(fill="x", padx=18, pady=6)
        form_card.grid_columnconfigure((1, 3), weight=1)

        ctk.CTkLabel(form_card, text="NIM", text_color=self.TEXT_MUTED, font=("Segoe UI", 11, "bold")).grid(
            row=0, column=0, padx=(18, 8), pady=(14, 6), sticky="w"
        )
        self.entry_nim = ctk.CTkEntry(
            form_card,
            placeholder_text="Contoh: 220101001",
            fg_color=self.GLASS_INPUT,
            border_color=self.BORDER_GLASS,
            text_color=self.TEXT_PRIMARY,
            corner_radius=10,
            height=36,
        )
        self.entry_nim.grid(row=0, column=1, padx=(0, 14), pady=(14, 6), sticky="ew")

        ctk.CTkLabel(form_card, text="Nama", text_color=self.TEXT_MUTED, font=("Segoe UI", 11, "bold")).grid(
            row=0, column=2, padx=(8, 8), pady=(14, 6), sticky="w"
        )
        self.entry_nama = ctk.CTkEntry(
            form_card,
            placeholder_text="Nama lengkap mahasiswa",
            fg_color=self.GLASS_INPUT,
            border_color=self.BORDER_GLASS,
            text_color=self.TEXT_PRIMARY,
            corner_radius=10,
            height=36,
        )
        self.entry_nama.grid(row=0, column=3, padx=(0, 18), pady=(14, 6), sticky="ew")

        ctk.CTkLabel(form_card, text="Jurusan", text_color=self.TEXT_MUTED, font=("Segoe UI", 11, "bold")).grid(
            row=1, column=0, padx=(18, 8), pady=(6, 14), sticky="w"
        )
        self.entry_jurusan = ctk.CTkEntry(
            form_card,
            placeholder_text="Contoh: Teknik Informatika",
            fg_color=self.GLASS_INPUT,
            border_color=self.BORDER_GLASS,
            text_color=self.TEXT_PRIMARY,
            corner_radius=10,
            height=36,
        )
        self.entry_jurusan.grid(row=1, column=1, padx=(0, 14), pady=(6, 14), sticky="ew")

        ctk.CTkLabel(form_card, text="IPK", text_color=self.TEXT_MUTED, font=("Segoe UI", 11, "bold")).grid(
            row=1, column=2, padx=(8, 8), pady=(6, 14), sticky="w"
        )
        self.entry_ipk = ctk.CTkEntry(
            form_card,
            placeholder_text="0.00 - 4.00",
            fg_color=self.GLASS_INPUT,
            border_color=self.BORDER_GLASS,
            text_color=self.TEXT_PRIMARY,
            corner_radius=10,
            height=36,
        )
        self.entry_ipk.grid(row=1, column=3, padx=(0, 18), pady=(6, 14), sticky="ew")

        # Baris Tombol Aksi
        btn_row = ctk.CTkFrame(self.root, fg_color="transparent")
        btn_row.pack(fill="x", padx=18, pady=8)

        ctk.CTkButton(
            btn_row,
            text="Tambah",
            command=self.tambah_data,
            fg_color=self.SUCCESS,
            hover_color=self.SUCCESS_HOVER,
            text_color="#FFFFFF",
            corner_radius=10,
            height=36,
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            btn_row,
            text="Ubah",
            command=self.ubah_data,
            fg_color=self.ACCENT,
            hover_color=self.ACCENT_HOVER,
            text_color="#061021",
            corner_radius=10,
            height=36,
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            btn_row,
            text="Hapus",
            command=self.hapus_data,
            fg_color=self.DANGER,
            hover_color=self.DANGER_HOVER,
            text_color="#FFFFFF",
            corner_radius=10,
            height=36,
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            btn_row,
            text="Bersihkan",
            command=self.clear_form,
            fg_color=self.GLASS_INPUT,
            hover_color=self.BORDER_GLASS,
            border_width=1,
            border_color=self.BORDER_GLASS,
            text_color=self.TEXT_PRIMARY,
            corner_radius=10,
            height=36,
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            btn_row,
            text="Refresh",
            command=self.load_data,
            fg_color=self.GLASS_INPUT,
            hover_color=self.BORDER_GLASS,
            border_width=1,
            border_color=self.BORDER_GLASS,
            text_color=self.ACCENT,
            corner_radius=10,
            height=36,
        ).pack(side="right")

        # Kartu Tabel Glass
        table_card = ctk.CTkFrame(
            self.root,
            fg_color=self.GLASS_CARD,
            corner_radius=16,
            border_width=1,
            border_color=self.BORDER_GLASS,
        )
        table_card.pack(fill="both", expand=True, padx=18, pady=(4, 18))

        table_inner = tk.Frame(table_card, bg="#10182B")
        table_inner.pack(fill="both", expand=True, padx=12, pady=12)

        columns = ("nim", "nama", "jurusan", "ipk")
        self.tree = ttk.Treeview(table_inner, columns=columns, show="headings", style="Glass.Treeview")
        self.tree.heading("nim", text="NIM")
        self.tree.heading("nama", text="Nama")
        self.tree.heading("jurusan", text="Jurusan")
        self.tree.heading("ipk", text="IPK")

        self.tree.column("nim", width=130, anchor="center")
        self.tree.column("nama", width=250, anchor="w")
        self.tree.column("jurusan", width=240, anchor="w")
        self.tree.column("ipk", width=90, anchor="center")

        scrollbar = ctk.CTkScrollbar(table_inner, orientation="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y", padx=(6, 0))

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        try:
            daftar_mahasiswa = self.usecase.get_all_mahasiswa()
            for m in daftar_mahasiswa:
                self.tree.insert("", "end", values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))
        except Exception as e:
            messagebox.showerror("Error API", f"Gagal memuat data:\n{e}")

    def tambah_data(self):
        try:
            self.usecase.tambah_mahasiswa(
                self.entry_nim.get(),
                self.entry_nama.get(),
                self.entry_jurusan.get(),
                self.entry_ipk.get(),
            )
            messagebox.showinfo("Sukses", "Data mahasiswa berhasil ditambahkan.")
            self.clear_form()
            self.load_data()
        except ValueError as ve:
            messagebox.showwarning("Validasi", str(ve))
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menambah data:\n{e}")

    def ubah_data(self):
        try:
            self.usecase.ubah_mahasiswa(
                self.entry_nim.get(),
                self.entry_nama.get(),
                self.entry_jurusan.get(),
                self.entry_ipk.get(),
            )
            messagebox.showinfo("Sukses", "Data mahasiswa berhasil diperbarui.")
            self.clear_form()
            self.load_data()
        except ValueError as ve:
            messagebox.showwarning("Validasi", str(ve))
        except Exception as e:
            messagebox.showerror("Error", f"Gagal mengubah data:\n{e}")

    def hapus_data(self):
        nim = self.entry_nim.get()
        if not nim:
            messagebox.showwarning("Peringatan", "Pilih data mahasiswa pada tabel terlebih dahulu.")
            return

        yakin = messagebox.askyesno("Konfirmasi", f"Hapus data mahasiswa dengan NIM {nim}?")
        if yakin:
            try:
                self.usecase.hapus_mahasiswa(nim)
                messagebox.showinfo("Sukses", "Data mahasiswa berhasil dihapus.")
                self.clear_form()
                self.load_data()
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus data:\n{e}")

    def on_row_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, "values")
            self.clear_form()
            self.entry_nim.insert(0, values[0])
            self.entry_nim.configure(state="disabled")
            self.entry_nama.insert(0, values[1])
            self.entry_jurusan.insert(0, values[2])
            self.entry_ipk.insert(0, values[3])

    def clear_form(self):
        self.entry_nim.configure(state="normal")
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_jurusan.delete(0, tk.END)
        self.entry_ipk.delete(0, tk.END)