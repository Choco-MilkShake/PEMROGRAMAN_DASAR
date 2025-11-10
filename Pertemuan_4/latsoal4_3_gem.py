# Program untuk menghitung deret Fibonacci
def fibonacci_recursive(n):
    """
    Menghitung angka Fibonacci ke-n menggunakan fungsi rekursif.
    """
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def main():
    """
    Fungsi utama untuk menjalankan program.
    """
    # (a) Meminta input jumlah angka n dari pengguna
    try:
        n = int(input("Masukkan jumlah angka deret Fibonacci yang ingin ditampilkan: "))
    except ValueError:
        print("Input tidak valid. Harap masukkan bilangan bulat.")
        return

    # Validasi input
    if n <= 0:
        print("Harap masukkan bilangan bulat positif.")
        return

    # (c) Menampilkan deret Fibonacci hingga n angka pertama
    print(f"Deret Fibonacci hingga {n} angka pertama adalah:")
    for i in range(n):
        # (b) Menggunakan fungsi rekursif untuk menghitung angka Fibonacci ke-i
        print(fibonacci_recursive(i), end=" ")
      # Baris baru untuk format yang lebih baik

main()