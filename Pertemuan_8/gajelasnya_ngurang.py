class kendaraan:
    def __init__(self):
        print('sebuah kendaraan dibentuk')

class mobil(kendaraan):
    def __init__(self):
        super().__init__()
        print('Mobil dibentuk')

class balap(mobil):
    def __init__(self):
        super().__init__()
        print('mobil balap telah dibuat')


obj = balap()