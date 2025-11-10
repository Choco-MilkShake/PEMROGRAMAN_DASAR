class NamaKosongError(Exception):
    def __init__(self, nama, pesan):
        self.pesan = pesan
        self.nama = nama
        super().__init__(pesan)

class UsiaTidakValidError(Exception):
    def __init__(self, usia, pesan):
        self.pesan = pesan
        self.usia = usia
        super().__init__(pesan)

class EmailTidakValidError(Exception):
    def __init__(self, email, pesan):
        self.pesan = pesan
        self.email = email
        super().__init__(pesan)


def login_nama():
    nama = input('Masukkan username anda : ')
    if nama == '':
        raise NamaKosongError(nama, 'Nama tidak boleh kosong, silahkan coba kembali')
    else:
        return nama


def login_usia():
    usia = int(input('Masukkan Usia Anda : '))
    if usia < 0:
        raise UsiaTidakValidError(usia, "Usia tidak bisa menggunakan sebuah angka negatif")
    elif usia > 120:
        raise UsiaTidakValidError(usia, 'Usia anda terlalu tua untuk seorang manusia')
    else: 
        return usia
    
def login_email():
    email = input('Masukkan Email anda : ')
    if '@' not in email:
        raise EmailTidakValidError(email, 'Email yang anda masukkan tidak valid (tidak ada "@")')
    else:
        return email
    
try:
    nama = login_nama()
    usia = login_usia()
    email = login_email()
except NamaKosongError as n:
    print(n.pesan)
except UsiaTidakValidError as u:
    print(u.pesan)
except EmailTidakValidError as e:
    print(e.pesan)
else:
    print('Akun Dibuat \n'
          f'Nama : {nama} \n'
          f'Usia : {usia} \n'
          f'Email : {email} \n')