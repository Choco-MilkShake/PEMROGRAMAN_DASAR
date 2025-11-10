class kendaraan:
    def __init__(self, merek):
        self.merek = merek

class mobil(kendaraan):
    def __init__(self, merek, jumlah_pintu):
        super().__init__(merek)
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        print(f'merek mobilnya adalah {self.merek} dan jumlah pintunya adalah {self.jumlah_pintu}')

m1 = mobil('honda', 4)
m1.info