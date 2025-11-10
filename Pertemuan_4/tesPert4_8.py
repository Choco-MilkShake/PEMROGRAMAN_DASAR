def factorial(n):
    if n ==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5))

'''factorial(5) = 5*factorial(4)
factorial(4) = 4factorial(3)
factorial(3) = 3factorial(2)
factorial(2) = 2factorial(1)
factorial(1) = 1 (kerjain dari bawah ke atas)'''
