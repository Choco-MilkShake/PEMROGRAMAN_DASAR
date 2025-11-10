import random
angka = random.randint(1, 50)
while True:
    jawaban = int(input('tebak sebuah angka antara 1-50 : '))
    if angka == jawaban:
        print('selamat jawaban anda benar')
        break
    elif angka > jawaban:
        print('salah, angkanya lebih besar')
    elif angka < jawaban:
        print('salah, angka lebih kecil')