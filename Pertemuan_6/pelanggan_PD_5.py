cabang_a = {"Andi", "Budi", "Citra", "Dewi", "Eka"}
cabang_b = {"Budi", "Dewi", "Farah", "Gilang", "Hadi"}

def dan():
    isi = []
    for a in cabang_a:
        for b in cabang_b:
            if a == b:
                isi.append(a)
    print(isi)

def atau():
    gabung = set()
    for a in cabang_a:
        gabung.add(a)
    for b in cabang_b:
        gabung.add(b)
    print(gabung)

def tidak_ada_di_a():
    caba = list(cabang_a)
    cabb = list(cabang_b)
    for b in cabb:
        if b in caba:
            cabb.remove(b)
    print(cabb)

def tidak_ada_di_b():
    caba = list(cabang_a)
    cabb = list(cabang_b)
    for a in caba:
        if a in cabb:
            caba.remove(a)
    print(caba)

def tidak_ada_di_a():
    caba = list(cabang_a)
    cabb = list(cabang_b)
    for b in cabb:
        if b in caba:
            cabb.remove(b)
    print(cabb)

def salah_satu():
    caba = list(cabang_a)
    cabb = list(cabang_b)
    for b in cabb:
        if b in caba:
            cabb.remove(b)
    for a in caba:
        if a in cabb:
            caba.remove(a)
    for x in caba:
        cabb.append(x)
    print(cabb)

dan()
atau()
tidak_ada_di_a()
tidak_ada_di_b()
salah_satu()