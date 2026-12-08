#Soal 4_Antrean Konsultasi Mahasiswa
#Nama : Herdiansah
#nim  : 22615065

# Input antrean awal
antrean = []
print("============= INPUT ANTREAN AWAL =============")
for i in range(3):
    nama = input(f"Masukkan Nama Antrean ke-{i+1}: ")
    antrean.append(nama)

# Input mahasiswa baru
nama_baru = input("\nMasukkan Nama Mahasiswa Baru: ")

# Input mahasiswa prioritas
nama_prioritas = input("Masukkan Nama Mahasiswa Prioritas: ")

# Menambahkan mahasiswa ke belakang antrean
antrean.append(nama_baru)

# Menambahkan mahasiswa prioritas ke depan
antrean.insert(0, nama_prioritas)

# Melayani mahasiswa pertama
dilayani = antrean.pop(0)

# Menampilkan hasil antrean
print("\n===================================================")
print("             ANTREAN KONSULTASI")
print("=====================================================")
print("Mahasiswa yang dilayani  :", dilayani)
print("Sisa antrean             :", antrean)
print("Jumlah orang tersisa     :", len(antrean))
print("Dua nama terdepan        :", antrean[:2])
print("=====================================================")