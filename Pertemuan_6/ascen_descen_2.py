nilai = [78,76,89,80,67,98]
ubah = []

def asc():
    while nilai:
        terkecil = nilai[0]
        for i in nilai:
            if i < terkecil:
                terkecil = i
        ubah.append(terkecil)
        nilai.remove(terkecil)
    print(ubah)

def desc():
    while nilai:
        terkecil = nilai[0]
        for i in nilai:
            if i > terkecil:
                terkecil = i
        ubah.append(terkecil)
        ubah.remove(terkecil)
    print(ubah)

pert = input('anda ingin asc atau des : ')
if pert == 'asc':
    asc()
elif pert == 'desc':
    desc()