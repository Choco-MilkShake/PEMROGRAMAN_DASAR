class kendaraan:
    def bergerak(self):
        print('kendaraan bergerak')

class mobil(kendaraan):
    def bergerak(self):
        print('mobil melaju di jalan')

class balap(kendaraan):
    def bergerak(self):
        print('mobil melaju dengan sangat cepat')

k = kendaraan()
m = mobil()
b = balap()

for obj in [k,m,b]:
    obj.bergerak()