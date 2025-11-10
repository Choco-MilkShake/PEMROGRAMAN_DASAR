def klasifikasi():
    nilai = int(input('masukkan nilai anda :'))
    if nilai >= 80:
        print('A')
    elif nilai >= 70:
        print('B')
    elif nilai >= 60:
        print('C')
    elif nilai >= 50:
        print('D')


a = 5
while a<=5:
    klasifikasi()
    a = a-1
    if a==0:
        break