#Bagian 1
try:
    angka = float(input('Masukkan sebuah angka : '))
    pembagi = float(input('Masukkan sebuah angka pembagi : '))
    hasil = angka/pembagi
    print(hasil)
except ZeroDivisionError:
    print('Sebuah angka tidak dapat dibagi oleh angka 0, silahkan coba kembali')

#Bagian 2
try:
    angka_bulat = int(input('masukkan sebuah angka bulat : '))
except ValueError :
    print('input yang anda masukkan bukan merupakan sebuah angka bulat')

#Bagian 3
try:
    nama_file = input('Masukkan nama file : ')
    with open(nama_file) as f:
        isi = f.read()
        print('isi file : ', isi)
except FileNotFoundError as e:
    print(f'Terjadi kesalahan : {e}') 
    print('File ndak ditemukan')