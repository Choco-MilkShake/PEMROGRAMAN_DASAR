kumpul = list(())
a = 1
while a > 0:
    nilai = input('masukkan nilai nilai anda : ')
    kumpul.append(nilai)
    if nilai == 'selesai' :
        break
kumpul.remove('selesai')
kumpul = [int(x) for x in kumpul]
print(kumpul)
rata2 = sum(kumpul)/len(kumpul)
print(rata2)
if rata2 >= 90:
    print('grade : A')
elif rata2 >= 85:
    print('grade : A-')
elif rata2 >= 80:
    print('grade : B+')
elif rata2 >= 75:
    print('grade : B')
elif rata2 >= 70:
    print('grade : B-')
elif rata2 >= 65:
    print('grade : C+')
elif rata2 >= 60:
    print('grade : C')
elif rata2 >= 55:
    print('grade : D')
elif rata2 >= 0:
    print('grade : E')