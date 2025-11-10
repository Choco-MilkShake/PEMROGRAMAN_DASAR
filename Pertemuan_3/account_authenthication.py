mail = str(input('masukkan email pradita anda : '))
password = str(input('masukkan password anda : '))
if 'pradita.ac.id' in mail :
    if len(password) >= 8 :
        print('selamat datang di aswaya')
    else:
        print('password kurang panjang')
else:
    print('akun pradita tidak terverifikasi')