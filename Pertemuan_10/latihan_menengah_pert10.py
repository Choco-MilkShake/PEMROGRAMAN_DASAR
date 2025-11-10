#Bagian 1
'''try: 
    angka = float(input('masukkan sebuah angka : '))
    pembagi = float(input('masukkan sebuah angka pembagi : '))
    hasil = angka/pembagi
except ZeroDivisionError:
    print('sebuah angka tidak dapat dibagi oleh 0, silahkan coba kembali!')
except ValueError:
    print('input yang anda masukkan tidak valid, silahkan coba kembali')
else :
    print(f'hasil dari operasi berikut adalah {hasil}')
finally:
    print('selesai memproses data!')
'''
#Bagian 2
class NilaiNegativeError(Exception):
    pass

def cek_positif(n):
    if n < 0:
        raise NilaiNegativeError()
    else:
        print('Angka yang anda masukkan valid')

try:
    angka_user = int(input('Masukkan sebuah angka : '))
    cek_positif(angka_user)
except NilaiNegativeError:
    print('Angka yang anda masukkan adalah sebuah angka negatif')
