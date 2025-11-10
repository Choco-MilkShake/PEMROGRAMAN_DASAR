produk = {'kopi', 'susu', 'gula', 'teh', 'kopi'}

print('Daftar produk unik:')
for p in produk:
    print('-', p)

produk.add('keju')
print('list produk :')
for p in produk:
    print('-', p)