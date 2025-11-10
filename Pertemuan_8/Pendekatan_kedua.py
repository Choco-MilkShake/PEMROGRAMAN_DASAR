class mobil:
    def __init__(self, merek, kecepatan = 0):
        self.merek = merek
        self.kecepatan = kecepatan
    
    def makin_cepat(self, velocity):
        self.kecepatan += velocity

    def info(self):
        print(f'{self.merek} melaju dengan kecepatan {self.kecepatan} km/jam')

mobil1 = mobil('Toyota')
mobil1.makin_cepat(50)
mobil1.info()