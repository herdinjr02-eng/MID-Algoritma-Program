
# Soal 5 - Arsip Peserta Praktikum
# Nama : Herdiansah
# NIM  : 22615065

import os

# Menentukan lokasi file
lokasi_file = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "peserta_praktikum.txt"
)

# Input tiga peserta awal
print("========================================")
print("       INPUT PESERTA PRAKTIKUM")
print("========================================")

peserta_awal = []

for i in range(3):
    nama = input(f"Masukkan nama peserta ke-{i+1}: ")
    peserta_awal.append(nama)

# Input murid baru
print("\n========================================")
print("          TAMBAH PESERTA BARU")
print("========================================")

peserta_baru = input("Masukkan nama murid baru: ")

# Menulis peserta awal ke file
with open(lokasi_file, "w", encoding="utf-8") as file:
    for nama in peserta_awal:
        file.write(nama + "\n")

# Menambahkan murid baru
with open(lokasi_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca seluruh isi file
with open(lokasi_file, "r", encoding="utf-8") as file:
    isi_file = file.read()

# Menampilkan arsip peserta
print("\n========================================")
print("        ARSIP PESERTA PRAKTIKUM")
print("========================================")
print(isi_file, end="")
print("========================================")
print("Data peserta berhasil disimpan!")
