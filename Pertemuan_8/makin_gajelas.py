class kendaraan:
    def __init__(self,merek):
        self.merek = merek

    def info(self):
        print(f'merek kendaraannya adalah {self.merek}')

class mobil(kendaraan):
    def __init__(self,merek,jumlah_pintu):
        self.merek = merek
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        print(f'Mobil {self.merek} dengan {self.jumlah_pintu} pintu')

k1 = kendaraan('Yamaha')
m1 = mobil('Toyota', 4)

k1.info()
m1.info()