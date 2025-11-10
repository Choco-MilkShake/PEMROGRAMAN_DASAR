siswa = [{'nama' : 'Andi', 'nilai' : [80,90,85]}, {'nama' : 'Budi', 'nilai': [60,70,65]}, {'nama' : 'citra', 'nilai' : [90,95,100]}]
for m in siswa:
    total = 0
    for n in m ['nilai']:
        total += n
    rata = total / len(m['nilai'])
    if rata >= 85:
        kategori = 'sangat baik'
    elif rata >= 70:
        kategori = 'cukup'
    else:
        kategori = 'perlu perbaikan'
    print(f'{m['nama']} - ', f'rata-rata :{rata :.1f}'f'({kategori})')