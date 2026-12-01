import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from src.usecases.mahasiswa_usecase import MahasiswaUseCase


ctk.set_appearance_mode("dark")


class MainWindow:
    # Palet solid modern (kontras tinggi, simetris, bersih)
    BG_MAIN = "#0F172A"
    BG_SURFACE = "#1E293B"
    BG_INPUT = "#0F172A"
    BORDER_COLOR = "#334155"
    TEXT_PRIMARY = "#F8FAFC"
    TEXT_SECONDARY = "#94A3B8"

    BTN_PRIMARY = "#3B82F6"
    BTN_PRIMARY_HOVER = "#2563EB"
    BTN_SUCCESS = "#10B981"
    BTN_SUCCESS_HOVER = "#059669"
    BTN_DANGER = "#EF4444"
    BTN_DANGER_HOVER = "#DC2626"
    BTN_NEUTRAL = "#334155"
    BTN_NEUTRAL_HOVER = "#475569"

    def __init__(self, root: ctk.CTk, usecase: MahasiswaUseCase):
        self.root = root
        self.usecase = usecase
        self.root.title("Manajemen Data Mahasiswa")
        self.root.geometry("860x600")
        self.root.minsize(820, 560)
        self.root.configure(fg_color=self.BG_MAIN)

        self._setup_table_style()
        self._setup_ui()
        self.load_data()

    def _setup_table_style(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Solid.Treeview",
            background=self.BG_SURFACE,
            foreground=self.TEXT_PRIMARY,
            fieldbackground=self.BG_SURFACE,
            borderwidth=0,
            rowheight=34,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Solid.Treeview.Heading",
            background="#0B1220",
            foreground=self.TEXT_PRIMARY,
            borderwidth=0,
            relief="flat",
            padding=(8, 8),
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Solid.Treeview",
            background=[("selected", self.BTN_PRIMARY)],
            foreground=[("selected", "#FFFFFF")],
        )
        style.map(
            "Solid.Treeview.Heading",
            background=[("active", "#162033")],
        )

    def _setup_ui(self):
        # 1. Header Simetris
        header = ctk.CTkFrame(
            self.root,
            fg_color=self.BG_SURFACE,
            corner_radius=12,
            border_width=1,
            border_color=self.BORDER_COLOR,
        )
        header.pack(fill="x", padx=20, pady=(18, 12))

        ctk.CTkLabel(
            header,
            text="Sistem Manajemen Data Mahasiswa",
            font=("Segoe UI", 19, "bold"),
            text_color=self.TEXT_PRIMARY,
        ).pack(anchor="w", padx=20, pady=(12, 2))

        ctk.CTkLabel(
            header,
            text="REST API • Clean Architecture",
            font=("Segoe UI", 12),
            text_color=self.TEXT_SECONDARY,
        ).pack(anchor="w", padx=20, pady=(0, 12))

        # 2. Form Input Simetris (2 kolom seimbang: label tetap, entry expand merata)
        form_card = ctk.CTkFrame(
            self.root,
            fg_color=self.BG_SURFACE,
            corner_radius=12,
            border_width=1,
            border_color=self.BORDER_COLOR,
        )
        form_card.pack(fill="x", padx=20, pady=(0, 12))
        form_card.grid_columnconfigure(1, weight=1, uniform="col")
        form_card.grid_columnconfigure(3, weight=1, uniform="col")

        label_font = ("Segoe UI", 11, "bold")
        entry_font = ("Segoe UI", 11)

        # Baris 0: NIM | Nama
        ctk.CTkLabel(form_card, text="NIM", font=label_font, text_color=self.TEXT_SECONDARY, width=70, anchor="w").grid(
            row=0, column=0, padx=(20, 8), pady=(16, 8), sticky="w"
        )
        self.entry_nim = ctk.CTkEntry(
            form_card,
            placeholder_text="Masukkan NIM",
            font=entry_font,
            fg_color=self.BG_INPUT,
            border_color=self.BORDER_COLOR,
            text_color=self.TEXT_PRIMARY,
            corner_radius=8,
            height=38,
        )
        self.entry_nim.grid(row=0, column=1, padx=(0, 16), pady=(16, 8), sticky="ew")

        ctk.CTkLabel(form_card, text="Nama", font=label_font, text_color=self.TEXT_SECONDARY, width=70, anchor="w").grid(
            row=0, column=2, padx=(16, 8), pady=(16, 8), sticky="w"
        )
        self.entry_nama = ctk.CTkEntry(
            form_card,
            placeholder_text="Masukkan nama lengkap",
            font=entry_font,
            fg_color=self.BG_INPUT,
            border_color=self.BORDER_COLOR,
            text_color=self.TEXT_PRIMARY,
            corner_radius=8,
            height=38,
        )
        self.entry_nama.grid(row=0, column=3, padx=(0, 20), pady=(16, 8), sticky="ew")

        # Baris 1: Jurusan | IPK
        ctk.CTkLabel(form_card, text="Jurusan", font=label_font, text_color=self.TEXT_SECONDARY, width=70, anchor="w").grid(
            row=1, column=0, padx=(20, 8), pady=(8, 16), sticky="w"
        )
        self.entry_jurusan = ctk.CTkEntry(
            form_card,
            placeholder_text="Masukkan jurusan",
            font=entry_font,
            fg_color=self.BG_INPUT,
            border_color=self.BORDER_COLOR,
            text_color=self.TEXT_PRIMARY,
            corner_radius=8,
            height=38,
        )
        self.entry_jurusan.grid(row=1, column=1, padx=(0, 16), pady=(8, 16), sticky="ew")

        ctk.CTkLabel(form_card, text="IPK", font=label_font, text_color=self.TEXT_SECONDARY, width=70, anchor="w").grid(
            row=1, column=2, padx=(16, 8), pady=(8, 16), sticky="w"
        )
        self.entry_ipk = ctk.CTkEntry(
            form_card,
            placeholder_text="Contoh: 3.75",
            font=entry_font,
            fg_color=self.BG_INPUT,
            border_color=self.BORDER_COLOR,
            text_color=self.TEXT_PRIMARY,
            corner_radius=8,
            height=38,
        )
        self.entry_ipk.grid(row=1, column=3, padx=(0, 20), pady=(8, 16), sticky="ew")

        # 3. Baris Tombol Aksi Sejajar
        action_bar = ctk.CTkFrame(self.root, fg_color="transparent")
        action_bar.pack(fill="x", padx=20, pady=(0, 12))

        btn_font = ("Segoe UI", 11, "bold")

        ctk.CTkButton(
            action_bar,
            text="Tambah",
            command=self.tambah_data,
            fg_color=self.BTN_SUCCESS,
            hover_color=self.BTN_SUCCESS_HOVER,
            text_color="#FFFFFF",
            font=btn_font,
            corner_radius=8,
            height=38,
            width=110,
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            action_bar,
            text="Ubah",
            command=self.ubah_data,
            fg_color=self.BTN_PRIMARY,
            hover_color=self.BTN_PRIMARY_HOVER,
            text_color="#FFFFFF",
            font=btn_font,
            corner_radius=8,
            height=38,
            width=110,
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            action_bar,
            text="Hapus",
            command=self.hapus_data,
            fg_color=self.BTN_DANGER,
            hover_color=self.BTN_DANGER_HOVER,
            text_color="#FFFFFF",
            font=btn_font,
            corner_radius=8,
            height=38,
            width=110,
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            action_bar,
            text="Reset Form",
            command=self.clear_form,
            fg_color=self.BTN_NEUTRAL,
            hover_color=self.BTN_NEUTRAL_HOVER,
            text_color=self.TEXT_PRIMARY,
            font=btn_font,
            corner_radius=8,
            height=38,
            width=115,
        ).pack(side="left")

        ctk.CTkButton(
            action_bar,
            text="Refresh Data",
            command=self.load_data,
            fg_color=self.BG_SURFACE,
            hover_color=self.BTN_NEUTRAL,
            border_width=1,
            border_color=self.BORDER_COLOR,
            text_color=self.TEXT_PRIMARY,
            font=btn_font,
            corner_radius=8,
            height=38,
            width=120,
        ).pack(side="right")

        # 4. Tabel Data Simetris
        table_card = ctk.CTkFrame(
            self.root,
            fg_color=self.BG_SURFACE,
            corner_radius=12,
            border_width=1,
            border_color=self.BORDER_COLOR,
        )
        table_card.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        table_wrapper = tk.Frame(table_card, bg=self.BG_SURFACE)
        table_wrapper.pack(fill="both", expand=True, padx=14, pady=14)

        columns = ("nim", "nama", "jurusan", "ipk")
        self.tree = ttk.Treeview(table_wrapper, columns=columns, show="headings", style="Solid.Treeview")

        self.tree.heading("nim", text="NIM", anchor="center")
        self.tree.heading("nama", text="Nama Lengkap", anchor="w")
        self.tree.heading("jurusan", text="Jurusan", anchor="w")
        self.tree.heading("ipk", text="IPK", anchor="center")

        self.tree.column("nim", width=140, minwidth=110, anchor="center", stretch=False)
        self.tree.column("nama", width=260, minwidth=180, anchor="w", stretch=True)
        self.tree.column("jurusan", width=250, minwidth=180, anchor="w", stretch=True)
        self.tree.column("ipk", width=90, minwidth=70, anchor="center", stretch=False)

        scrollbar = ctk.CTkScrollbar(table_wrapper, orientation="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y", padx=(8, 0))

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