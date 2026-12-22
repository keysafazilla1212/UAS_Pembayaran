import tkinter as tk
from tkinter import ttk, messagebox

# Fungsi mengubah angka menjadi format rupiah
def format_rupiah(nilai):
    return f"{nilai:,.2f}".replace(",", "#").replace(".", ",").replace("#", ".")

# Fungsi membaca angka dari input
def ambil_angka(entry):
    try:
        nilai = entry.get().strip()
        nilai = nilai.replace(".", "").replace(",", ".")
        return float(nilai) if nilai else 0
    except ValueError:
        return 0

# Fungsi menghitung pembayaran
def hitung(event=None):
    total = ambil_angka(entry_total)
    tunai = ambil_angka(entry_tunai)
    debit = ambil_angka(entry_debit)
    kredit = ambil_angka(entry_kredit)

    deposit = ambil_angka(entry_deposit)

    total_bayar = tunai + debit + kredit + deposit
    kembali = total_bayar - total

    label_bayar.config(text=format_rupiah(total_bayar))

    if kembali >= 0:
        label_kembali.config(text=format_rupiah(kembali))
    else:
        label_kembali.config(text="Kurang " + format_rupiah(abs(kembali)))

# Fungsi menyimpan pembayaran
def simpan():
    total = ambil_angka(entry_total)
    bayar = (
        ambil_angka(entry_tunai)
        + ambil_angka(entry_deposit)
        + ambil_angka(entry_debit)
        + ambil_angka(entry_kredit)
    )

    if total <= 0:
        messagebox.showwarning("Peringatan", "Masukkan total pembayaran!")
    elif bayar < total:
        messagebox.showwarning("Peringatan", "Pembayaran belum mencukupi!")
    else:
        messagebox.showinfo(
            "Pembayaran",
            "Pembayaran berhasil disimpan!\n"
            f"Total: Rp {format_rupiah(total)}\n"
            f"Bayar: Rp {format_rupiah(bayar)}\n"
            f"Kembali: Rp {format_rupiah(bayar-total)}"
        )

# Fungsi membatalkan
def batal():
    for entry in [
        entry_total, entry_tunai,
        entry_deposit, entry_debit, entry_kredit
    ]:
        entry.delete(0, tk.END)
        entry.insert(0, "0")

    bank_debit.set("")
    bank_kredit.set("")
    hitung()

# Membuat jendela utama
root = tk.Tk()
root.title("Form Pembayaran")
root.geometry("720x510")
root.configure(bg="#eeeeee")
root.resizable(False, False)

# Frame utama
frame = tk.Frame(
    root,
    bg="white",
    padx=25,
    pady=20,
    relief="solid",
    bd=1
)
frame.pack(fill="both", expand=True, padx=20, pady=15)

# Judul
tk.Label(
    frame,
    text="Pembayaran",
    font=("Arial", 13),
    bg="white"
).grid(row=0, column=0, sticky="w", pady=10)

# Total pembayaran
tk.Label(
    frame,
    text="Total :",
    font=("Arial", 12),
    bg="white"
).grid(row=1, column=0, sticky="w", pady=10)

entry_total = tk.Entry(
    frame,
    font=("Arial", 23, "bold"),
    width=18,
    justify="right"
)
entry_total.grid(row=1, column=1, columnspan=2, sticky="w")
entry_total.insert(0, "17248")

# Fungsi membuat kolom pembayaran
def buat_kolom(baris, nama, nilai="0"):
    tk.Label(
        frame,
        text=nama,
        font=("Arial", 11),
        bg="white"
    ).grid(row=baris, column=0, sticky="w", pady=10)

    entry = tk.Entry(
        frame,
        font=("Arial", 11),
        width=18,
        justify="right"
    )
    entry.grid(row=baris, column=1, sticky="w")
    entry.insert(0, nilai)
    entry.bind("<KeyRelease>", hitung)

    return entry

entry_tunai = buat_kolom(2, "Tunai :", "20000")
entry_deposit = buat_kolom(3, "Deposit :", "0")
entry_debit = buat_kolom(4, "Kartu Debit :", "0")
entry_kredit = buat_kolom(5, "Kartu Kredit :", "0")

# Pilihan bank
tk.Label(
    frame,
    text="Bank :",
    font=("Arial", 10),
    bg="white"
).grid(row=4, column=2, padx=10)

bank_debit = tk.StringVar()
pilihan_debit = ttk.Combobox(
    frame,
    textvariable=bank_debit,
    values=["BCA", "BRI", "BNI", "Mandiri", "BSI"],
    width=15,
    state="readonly"
)
pilihan_debit.grid(row=4, column=3)

tk.Label(
    frame,
    text="Bank :",
    font=("Arial", 10),
    bg="white"
).grid(row=5, column=2, padx=10)

bank_kredit = tk.StringVar()
pilihan_kredit = ttk.Combobox(
    frame,
    textvariable=bank_kredit,
    values=["BCA", "BRI", "BNI", "Mandiri", "BSI"],
    width=15,
    state="readonly"
)
pilihan_kredit.grid(row=5, column=3)

# Total bayar
tk.Label(
    frame,
    text="Total Bayar :",
    font=("Arial", 12, "bold"),
    bg="white"
).grid(row=6, column=0, sticky="w", pady=15)

label_bayar = tk.Label(
    frame,
    text="20.000,00",
    font=("Arial", 17, "bold"),
    bg="#dddddd",
    width=20
)
label_bayar.grid(row=6, column=1, sticky="w")

# Kembalian
tk.Label(
    frame,
    text="Kembali :",
    font=("Arial", 12, "bold"),
    bg="white"
).grid(row=7, column=0, sticky="w", pady=10)

label_kembali = tk.Label(
    frame,
    text="2.752,00",
    font=("Arial", 17, "bold"),
    bg="#dddddd",
    width=20
)
label_kembali.grid(row=7, column=1, sticky="w")

# Tombol
frame_tombol = tk.Frame(frame, bg="white")
frame_tombol.grid(
    row=8,
    column=0,
    columnspan=4,
    pady=20
)

tk.Button(
    frame_tombol,
    text="Simpan + Cetak",
    font=("Arial", 10),
    width=15,
    command=simpan
).pack(side="left", padx=5)

tk.Button(
    frame_tombol,
    text="Simpan",
    font=("Arial", 10),
    width=12,
    command=simpan
).pack(side="left", padx=5)

tk.Button(
    frame_tombol,
    text="Batal",
    font=("Arial", 10),
    width=12,
    command=batal
).pack(side="left", padx=5)

# Menghitung saat total berubah
entry_total.bind("<KeyRelease>", hitung)

root.mainloop()