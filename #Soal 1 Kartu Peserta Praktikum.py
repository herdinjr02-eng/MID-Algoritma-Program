#Soal 1_Kartu Peserta Praktikum
#Nama : Herdiansah
#NIM  : 22615065

import code

print("="*50)
print("Masukkan Data Peserta")
print("="*50)

#Input Data Peserta
nama  = input("Nama Peserta    : ")
nim   = input("NIM             : ")
kelas = input("Kelas           : ")
kode_peserta =(kelas + "-" + nim[-3:])

#Membersihkan dan Mengubah Format Data
nama = nama.strip().title()
nim = nim.strip()
kelas = kelas.strip().upper()
code  = kode_peserta.strip()

#Menampilkan Kartu peserta Praktikum
print("="*50)
print("        KARTU PESERTA PRAKTIKUM")
print("="*50)
print(f"Nama Peserta  : {nama}")
print(f"NIM           : {nim}")
print(f"Kelas         : {kelas}")
print(f"Code          : {code}")
print("="*50)