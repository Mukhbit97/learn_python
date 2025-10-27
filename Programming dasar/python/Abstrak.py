
# abstrasi adalah proses menyembunyikan detail implementasi dan hanya menampilkan fungsional penting kepada pengguna
# dalam absteraksi kita bisa fokus pada "apa yang dilakukan" dari pada " bagaimana cara melakukannya"
# abstaraksi dengan abstarak class 
from abc import ABC, abstractmethod

# abstrak class
class Hewan(ABC):
   @abstractmethod
   def suara(self):
      pass

# subclass yang mengimplementasikan abstrak method
class Kucing(Hewan):
   def suara(self):
      return "Meow"
   
class Anjing(Hewan):
   def suara(self):
      return "Guk Guk"
   
# Tidak bisa langsung membuat object dari class abstract
# h = Hewan()  # Error!

# hanya bisa dari subclass
k = Kucing()
a = Anjing()

print(k.suara())
print(a.suara())


class Pembayaran(ABC):
   @abstractmethod
   def bayar(self, jumlah):
      pass

class Gopay(Pembayaran):
   def bayar(self, jumlah):
      print(f"Bayar {jumlah} menggunakan GoPay")

class Dana(Pembayaran):
   def bayar(self, jumlah):
      print(f"Bayar {jumlah} menggunakan Dana")

# Menggunakan abstraction
def proses_pembayaran(pembayaran, jumlah):
   pembayaran.bayar(jumlah)

# Memanggil dengan berbagai metode
proses_pembayaran(Gopay(), 50000)
proses_pembayaran(Dana(), 75000)