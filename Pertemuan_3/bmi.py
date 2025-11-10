berat = float(input('masukkan berat anda : '))
tinggi = float(input('masukkan tinggi anda (cm)'))
tinggi = tinggi/100
hasil = berat/tinggi**2
print (hasil)
if hasil < 18.5:
    dia = 'kurus'
    print(dia)
elif hasil >= 18.5:
    dia = 'normal'
    print(dia)
elif hasil >= 25:
    dia = 'overweight'
    print(dia)
elif hasil >= 30:
    dia = 'obesitas'
    print(dia)
match dia:
    case 'kurus':
        print('makan')
    case 'normal':
        print('pertahankan')
    case 'overweight':
        print('ngegym')
    case 'obesitas':
        print('sedot lemak')