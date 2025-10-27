
# dalam python akses level ditentukan dengan konversi nama atribut
# public  => self.nama
# protected => ditandai dengan satu garis bawah self._alamat
# private => ditandai dengan dua garis bawah self.__saldo

# contoh encapsulasi dengan private attribute
class BankAccount:
   def __init__(self, saldo_awal):
      self.__saldo = saldo_awal # private attribute

   # getter
   def lihat_saldo(self):
      return self.__saldo
   
   # setter
   def setor(self, jumlah):
      if jumlah > 0:
         self.__saldo += jumlah
      else:
         print("jumlah setor harus positif")

   def tarik(self, jumlah):
      if 0 < jumlah <= self.__saldo:
         self.__saldo -= jumlah
      else:
         print("saldo tidak cukup atau jumlah tidak valid")

# membuat objek
akun = BankAccount(1000)

# mengakses saldo lewat method (bukan langsung)
print("saldo awal : ", akun.lihat_saldo())

akun.setor(500)
print("setelah setor: ", akun.lihat_saldo())

akun.tarik(300)
print("setelah tarik :", akun.lihat_saldo())