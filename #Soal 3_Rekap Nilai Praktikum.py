#Soal 3_Rekap Nilai Praktikum
#Nama : Herdiansah
#Nim   : 22615065

# Menyimpan data mahasiswa
data = []

# Input data 3 mahasiswa
for i in range(3):
    print("\nData Mahasiswa ke-", i + 1)

    nama = input("Masukkan Nama Mahasiswa : ")
    tugas = float(input("Masukkan Nilai Tugas   : "))
    kuis = float(input("Masukkan Nilai Kuis    : "))
    data.append((nama, tugas, kuis))

# Menyimpan total nilai akhir
total = 0

# Menampilkan tabel rekap nilai
print("\n================================================")
print("              REKAP NILAI PRAKTIKUM")
print("================================================")
print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("------------------------------------------------")

# Menghitung nilai menggunakan satu loop
for nama, tugas, kuis in data:
    akhir = (0.60 * tugas) + (0.40 * kuis)
    total += akhir
    print(f"{nama:<12}{tugas:>10.2f}{kuis:>10.2f}{akhir:>15.2f}")

# Menghitung rata-rata kelas
rata = total / len(data)
print("------------------------------------------------")
print(f"{'Rata-rata Kelas':<32}{rata:>15.2f}")
print("================================================")