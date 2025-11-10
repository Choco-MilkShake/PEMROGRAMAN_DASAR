class UsiaTidakValidError(Exception):
    def __init__(self , usia , pesan="Usia tidak valid."):
        self.usia = usia
        self.pesan = pesan
        super().__init__(self.pesan)

def input_usia ():
    usia = int(input("Masukkan usia Anda: "))
    raise UsiaTidakValidError(usia, 'salah')  
    return usia

try:
    umur = input_usia ()
    print("Usia Anda adalah:", umur)
except UsiaTidakValidError as e:
    print(f"Error: {e.pesan} (diberikan: {e.usia})")
except ValueError:
    print("Error: Input harus berupa angka.")