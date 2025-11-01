
try:
   # kode yang mungkin error
   angka = int(input("Masukkan angka : "))
   hasil = 10 / angka
except ValueError:
   print("input harus angka!")
except ZeroDivisionError:
   print("tidak bisa dibagi dengan nol!")