hasil = True
angka = int(input('masukkan sebuah angka : '))

if angka == 2:
    print('Angka Prima')
elif angka != 2:
    for i in range(2, angka):
        if angka%i == 0:
            print('Bukan angka prima')
            hasil = False
            break
    if hasil == True:
        print('Angka Prima')
        