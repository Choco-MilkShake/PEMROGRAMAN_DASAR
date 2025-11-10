def kkm(nilai, mini=60):
    print(f'nilai minimal utk matkul ini adalah {mini}')
    if nilai >= mini:
        print('selamat anda lulus')
    elif nilai < mini:
        print('anda tidak lulus')

mtk = float(input('masukkan nilai Mtk anda : '))
fisika = float(input('masukkan nilai fisika anda : '))
kimia = float(input('masukkan nilai kimia anda : '))

kkm(mtk, 80)
kkm(fisika ,70)
kkm(kimia)