
# Membuat class
class Mahasiswa:
   def __init__(self,nama,jurusan):
      self.nama = nama
      self.jurusan = jurusan

   def sapa(self):
      print(f"halo, nama saya {self.nama} dari jurusan {self.jurusan}")

# membuat object dari class
mhs1 = Mahasiswa("Budi", "Informatika")
mhs2 = Mahasiswa("Siti", "Sistem Informasi")

# Memanggil Method
mhs1.sapa()
mhs2.sapa()

class PersegiPanjang:
   def __init__(self, panjang, lebar):
      self.panjang = panjang
      self.lebar = lebar
   
   def luas(self):
      return self.panjang * self.lebar
   
   def keliling(self):
      return 2 * (self.panjang + self.lebar)
   
pp = PersegiPanjang(5, 3)
print("luas:", pp.luas())
print("keliling:", pp.keliling())

class BankAccount:
   def __init__(self, saldo):
      self.__saldo = saldo  # private attribute

   def lihat_saldo(self):
      return self.__saldo

   def setor(self, jumlah):
      self.__saldo += jumlah

akun = BankAccount(1000)
akun.setor(500)
print("Saldo:", akun.lihat_saldo())

