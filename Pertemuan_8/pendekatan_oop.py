class orang:
    nama_univ = 'Pradita University'

    def __init__(self,nama,umur):
        self.nama = nama
        self.umur = umur

    def sapa(self):
        print(f'halo nama saya {self.nama}, dan saya umur {self.umur}')

o1 = orang('rani', 21)
o1.sapa()
print(o1.nama_univ)