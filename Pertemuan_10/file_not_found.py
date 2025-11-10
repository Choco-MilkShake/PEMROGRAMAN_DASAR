try:
    nama_file = input('Masukkan nama file : ')
    with open(nama_file) as f:
        isi = f.read()
        print('isi file : ', isi)
except FileNotFoundError as e:
    print(f'Terjadi kesalahan : {e}') 
    print('File ndak ditemukan')