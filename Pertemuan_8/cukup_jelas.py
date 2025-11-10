class hewan():
    def __init__(self):
        print('pokonya ada suara')

class kucing(hewan):
    def __init__(self):
        print('ngaong')

class anjing(hewan):
    def __init__(self):
        print('guk')

list_hewan = [hewan(), kucing(), anjing()]

for i in list_hewan:
    print(i)