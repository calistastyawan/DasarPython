#Praktikum Dasar Python
# 1. Variabel dan Tipe Data

# a. Buat 3 variabel bertipe data: int, float, str, dan list
angka_int = 10
angka_float = 3.14
teks = "Belajar Python"
daftar = [1, 2, 3, 4, 5]

# b. Tampilkan tipe datanya dengan fungsi type().
print("Tipe data angka_int:", type(angka_int))
print("Tipe data angka_float:", type(angka_float))
print("Tipe data teks:", type(teks))
print("Tipe data daftar:", type(daftar))


# 2. List dan Manipulasi

# a. Buat list belanja (beras, minyak, dan telur)
list_belanja = ["ikan", "skincare", "telur"]

# b. Tambahkan item gula dan kopi menggunakan fungsi append()
list_belanja.append("kue")
list_belanja.append("susu")

# c. Tampilkan semua item dengan perulangan
print("Daftar belanja:")
for item in list_belanja:
    print("-", item)



# 3. Dictionary

# a. Buat dictionary harga belanjaan
harga_belanja = {
    "ikan": 12000,
    "skincare": 30000,
    "telur": 24000,
    "kue": 15000,
    "susu": 17000
}

# b. Hitung total harga semua belanjaan
total_harga = sum(harga_belanja.values())

print("Daftar Harga Belanjaan:")
for barang, harga in harga_belanja.items():
    print(f"- {barang}: Rp{harga}")

print("\nTotal Harga Belanjaan: Rp", total_harga)


# 4. Fungsi

# a. Buat fungsi untuk menghitung luas dan keliling persegi panjang
def hitung_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling


p = 10
l = 5
luas, keliling = hitung_persegi_panjang(p, l)

print(f"Panjang: {p}")
print(f"Lebar: {l}")
print(f"Luas Persegi Panjang: {luas}")
print(f"Keliling Persegi Panjang: {keliling}")


