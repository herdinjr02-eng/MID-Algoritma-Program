# Soal 2 - Nota Pembelian Paket Praktikum
# Nama : Herdiansah
# NIM  : 22615065

# Input nama dan harga produk
nama_produk = input("Masukkan Nama Produk : ")
harga = float(input("Masukkan Harga Produk : "))

# Menyimpan data produk dalam tuple
produk = (nama_produk, harga)

# Input jumlah pembelian
jumlah = int(input("Masukkan Jumlah Pembelian : "))

# Mengambil data produk dari tuple
nama = produk[0]
harga = produk[1]

# Menghitung subtotal
subtotal = harga * jumlah

# Menghitung diskon menggunakan if-else
if subtotal >= 150000:
    diskon = subtotal * 0.10
else:
    diskon = 0

# Menghitung total pembayaran
bayar = subtotal - diskon

# Menampilkan nota pembelian
print("\n" + "=" * 50)
print("             NOTA PEMBELIAN")
print("=" * 50)

print(f"{'Nama Produk':<18}: {nama}")
print(f"{'Jumlah':<18}: {jumlah:>12}")
print(f"{'Harga Satuan':<18}: Rp{harga:>12,.2f}")
print(f"{'Subtotal':<18}: Rp{subtotal:>12,.2f}")
print(f"{'Diskon':<18}: Rp{diskon:>12,.2f}")

print("-" * 50)
print(f"{'Total Bayar':<18}: Rp{bayar:>12,.2f}")
print("=" * 50)
