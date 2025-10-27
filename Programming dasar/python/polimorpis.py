
# secara sederhana polimorphis berarti satu nama banyak bentuk / sebuah method ( fungsi ) dapat memiliki perilaku berbeda tergantung object yang memanggilnya

# polimorphis pada method
class Kucing:
   def suara(self):
      return "Meow"
   
class Anjing:
   def suara(self):
      return "Guk guk"
   
# polimorphis in action
hewan = [Kucing(), Anjing()]

for h in hewan:
   print(h.suara())

# polimorphis dengan inheriten
# subclass bisa menimpa method dari parent class lalu dipanggil dengan cara yang sama
class Hewan:
   def suara(self):
      return "Hewan Bersuara"
   
class Burung(Hewan):
   def suara(self):
      return "berkicau"
   
class Monyet(Hewan):
   def suara(self):
      return "Auuu"

# semua object diperlakukan sama sebagai "hewan"
daftar_hewan = [Burung(), Monyet(), Hewan()]

for h in daftar_hewan:
   print(h.suara())

# polimorphis dengan funsi
# kita juga bisa membuat fungsi yang menrima parameter object dari berbagai class asalkan class tersebut memiliki method yang sama
def cetak_suara(hewan):
   print(hewan.suara())

cetak_suara(Burung())
cetak_suara(Monyet())

