kata = input('masukkan sebuah kata : ')
kata = kata.lower()
balik = ''
for i in kata:
    balik = i + balik

if kata == balik:
    print(f'{kata} adalah sebuah kata palindrome')
else:
    print(f'{kata} bukan sebuah kata palindrome')