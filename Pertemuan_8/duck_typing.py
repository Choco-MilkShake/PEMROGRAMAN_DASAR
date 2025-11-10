class burung:
    def terbang(self):
        print('burung terbang di langit')

class pesawat:
    def terbang(self):
        print('pesawat lepas landas')

def uji_terbang(obj):
    obj.terbang()

uji_terbang(burung())
uji_terbang(pesawat())