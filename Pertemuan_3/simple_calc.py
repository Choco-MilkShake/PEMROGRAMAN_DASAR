a = float(input('insert number here : '))
b = float(input('insert ur second number : '))
op = input('masukkan operasi yang ingin anda lakukan : ')
if op == '+':
    print(a+b)
elif op == '-':
    print(a-b)
elif op == '/':
    print(a/b)
elif op == '*':
    print(a*b)
else:
    print('operasi tidak valid (error)')