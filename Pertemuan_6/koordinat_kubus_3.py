kubus = {'X' : 0, 'Y' : 0, 'Z' : 0}

for b in range(1,9):
    for i in kubus:
        kord = int(input(f'masukkan kooordinat {i} kubus {b} : '))
        kubus[i] += kord

for a in kubus:
    kubus[a] /= 8
print(f'Koordinat tengah dari kubus tersebut adalah {kubus}')