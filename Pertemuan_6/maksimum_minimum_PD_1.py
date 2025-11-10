nilai = [87,89,65,78,98,76,56,96]

def maks():
    tertinggi = nilai[0]
    for i in nilai:
        if tertinggi < i:
            tertinggi = i
    print(tertinggi)

def minim(): 
    terendah = nilai[0]
    for i in nilai:
        if terendah > i:
            terendah = i
    print(terendah)

def spec():
    point = int(input('masukkan angka yang ingin anda dapatkan : '))
    for i in nilai:
        if i == point:
            hasil = True
            break
        else:
            hasil = False
    if hasil == True:
        print('Nilai yang anda masukkan terdapat di dalam list')
    elif hasil == False:
        print('Nilai yang anda masukkan tidak terdapat di dalam list')

pert = input('Masukkan perintah yang ingin anda berikan : ')
if pert == 'maks':
    maks()
elif pert == 'min':
    minim()
elif pert == 'spesifik':
    spec()