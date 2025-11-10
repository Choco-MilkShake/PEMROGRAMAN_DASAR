while True:
    try:
        angka = float(input('Masukkan sebuah angka : '))
        pembagi = float(input('Masukkan sebuah angka pembagi : '))
        hasil = angka/pembagi
    except ZeroDivisionError:
        print('Angka tidak boleh dibagi oleh 0')
    except ValueError:
        print('Angka invalid')
    if angka == 0:
        break