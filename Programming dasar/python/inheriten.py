
# parent class
class Hewan:
   def __init__(self, nama):
      self.nama = nama

   def suara(self):
      print("Hewan ini memiliki suara. ")

# child class
class Kucing(Hewan):
   def suara(self):
      print(f"{self.nama} mengeong : Meow! ")

class Anjing(Hewan):
   def suara(self):
      print(f"{self.nama} menggongong : Guk guk!")

# membuat object dari class turunan
neko = Kucing("Tom")
inu = Anjing("Spike")

neko.suara()
inu.suara()


# menggunakan super() untuk akses parent dan menambah fungsional baru tanpa harus menghapus yang lama
class Mahasiswa:
   def __init__(self, nama, jurusan):
      self.nama = nama
      self.jurusan = jurusan

   def info(self):
      print(f"Nama : {self.nama}, Jurusan : {self.jurusan}")

class MahasiswaBaru(Mahasiswa):
   def __init__(self, nama, jurusan, tahun_masuk):
      super().__init__(nama, jurusan) # memanggil construktor parent
      self.tahun_masuk = tahun_masuk

   def info(self):
      super().info() # memanggil method parent
      print(f"tahun masuk : {self.tahun_masuk}")

maba = MahasiswaBaru("Andi", "Informatika", 2025)
maba.info()
      