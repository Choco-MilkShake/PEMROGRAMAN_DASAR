class mahasiswa():
    def __init__(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

    def info(self):
        print(f'Nama : {self.nama} \p NIM : {self.nim} \p Jurusan {self.jurusan}')

