produk_harga = [
{"nama": "Laptop", "harga": 9500000} ,
{"nama": "Mouse", "harga": 150000} ,
{"nama": "Keyboard", "harga": 350000} ,
{"nama": "Monitor", "harga": 2200000}]

produk_stok = [
{"nama": "Laptop", "stok": 3},
{"nama": "Mouse", "stok": 25},
{"nama": "Keyboard", "stok": 10},
{"nama": "Monitor", "stok": 4}]

hasil_listing = []
for a in produk_harga:
    for b in produk_stok:
        if a["nama"] == b["nama"]:
            harga = a["harga"]
            stok = b["stok"]
    hasil_listing.append({
            "nama": a["nama"],
            "harga": harga,
            "stok": stok})
        
print(hasil_listing)