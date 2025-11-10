a = int(input('masukkan angka yang ingin difaktorialkan : '))
hasil = 1
for i in range (2, a+1):
    hasil *= i

print(f'hasilnya adalah : {hasil}')