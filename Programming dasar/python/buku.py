
# Buat class untuk sebuah buku
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis
        self.dibaca = False

    def tampilkan_info(self):
        status = "sudah dibaca" if self.dibaca else "belum dibaca"
        print(f"Buku '{self.judul}' oleh {self.penulis} ({status})")

    def tandai_sudah_dibaca(self):
        self.dibaca = True
        print(f"Anda telah menandai buku '{self.judul}' sebagai sudah dibaca.")

# --- Sekarang, mainkan dengan class ini ---
# 1. Cetak dua objek buku
buku1 = Buku("Atomic Habits", "James Clear")
buku2 = Buku("The Lean Startup", "Eric Ries")

# 2. Tampilkan info keduanya sebelum ada perubahan
print("--- Sebelum dibaca ---")
buku1.tampilkan_info()
buku2.tampilkan_info()

# 3. Gunakan method untuk salah satu buku
print("\n--- Setelah buku 1 dibaca ---")
buku1.tandai_sudah_dibaca()

# 4. Tampilkan info lagi untuk melihat perubahannya
buku1.tampilkan_info()
buku2.tampilkan_info()