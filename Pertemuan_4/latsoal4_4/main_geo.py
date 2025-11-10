from fungsigeo import geometryle as geo

p = float(input('masukkan panjang persegi : '))
t = float(input('masukkan tinggi persegi : '))
s = float(input('masukkan sisi sebuah persegi : '))

print(f'keliling persegi kamu adalah {geo.keliling_persegi(p,t)} dan luasnya adalah {geo.luas_persegi(p,t)}')
print(f'keliling kotak kamu adalah {geo.keliling_kotak(s)} dan luasnya adalah {geo.luas_kotak(s)}')