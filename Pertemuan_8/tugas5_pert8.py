import math

class BangunDatar:
    def luas(self):
        print("Metode luas() harus dioverride di kelas turunan")
    def keliling(self):
        print("Metode keliling() harus dioverride di kelas turunan")

class Persegi(BangunDatar):
    def __init__(self , sisi):
        self.sisi = sisi
    def luas(self):
        return self.sisi * self.sisi
    def keliling(self):
        return self.sisi * 4

class PersegiPanjang(BangunDatar):
    def __init__(self , panjang , lebar):
        self.panjang = panjang
        self.lebar = lebar
    def luas(self):
        return self.panjang * self.lebar
    def keliling(self):
        return (self.panjang*2) + (self.lebar*2)

class Lingkaran(BangunDatar):
    def __init__(self , jari_jari):
        self.jari_jari = jari_jari
    def luas(self):
        return math.pi * self.jari_jari ** 2
    def keliling(self):
        return math.pi * 2 * self.jari_jari

class segitiga(BangunDatar):
    def __init__(self, tinggi, alas):
        self.tinggi = tinggi
        self.alas = alas
    def luas(self):
        return 0.5 * self.alas * self.tinggi
    def keliling(self):
        return (((((self.alas/2)**2 + self.tinggi**2)**0.5)*2)+ self.alas)
    
# Daftar objek dari berbagai kelas turunan
bangun_list = [
Persegi (5),
PersegiPanjang(4, 6),
Lingkaran (7),
segitiga (4,6)
]

# Menghitung luas setiap bangun secara polimorfik
for b in bangun_list:
    print(f"Luas {b.__class__.__name__}: {b.luas():.2f}")
    print(f'Keliling {b.__class__.__name__}: {b.keliling():.2f}')