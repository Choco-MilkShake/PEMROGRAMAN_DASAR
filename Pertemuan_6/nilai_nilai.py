nilai_ujian = [70,85,90,67,88,92,74,90,81]
def maxim():
    nilai_maksimum = max(nilai_ujian)
    print(nilai_maksimum)
    return nilai_maksimum

def minim():
    nilai_minimum = min(nilai_ujian)
    print(nilai_minimum)
    return nilai_minimum

def specific():
    if nilai_ditanya in nilai_ujian:
        print('nilai anda ada di dalam list')
    else:
        print('nilai anda tidak ada di dalam list')

pert = input('Nilai apa yang ingin anda cari? ')
if pert == 'tinggi':
    maxim()
elif pert == 'rendah':
    minim()
elif pert == 'spesifik':
    nilai_ditanya = int(input('masukkan angka yang ingin anda cari : '))
    specific()