
# Membaca isi file
file = open("data.txt", "r")  # "r" = read
print(file.read()) # membaca seluruh isi file
file.close() # wajib di panggil supaya file ditutup setelah di gunakan

# membaca file baris per baris
file = open("data.txt", "r")
for baris in file:
   print(baris.strip())  # strip() untuk hapus newline
file.close()

# menulis ke dalam file
# Menulis file baru atau menimpa file lama
file = open("data.txt", "w") # "w"vartinya write
file.write("Halo, ini data baru!\n") # jika file suda ada isinya akan dihapus dan diganti dengan yang baru
file.write("Baris kedua...\n") # digunakan untuk menambah teks kedalam file
file.close()


# Menambah data di akhir file
file = open("data.txt", "a") # "a" artinya append digunakan untuk menambah data di akhir baris file tanpa menghapus yang lama
file.write("Baris tambahan...\n")
file.close()


# with agar file otomatis tertutup setelah digunakan
with open("data.txt", "r") as file:
   isi = file.read()
   print(isi)


# Menulis file
with open("contoh.txt", "w") as file:
   file.write("Belajar Python itu menyenangkan!\n")

# Menambah data
with open("contoh.txt", "a") as file:
   file.write("Tambahan baris kedua.\n")

# Membaca file
with open("contoh.txt", "r") as file:
   for baris in file:
      print(baris.strip())