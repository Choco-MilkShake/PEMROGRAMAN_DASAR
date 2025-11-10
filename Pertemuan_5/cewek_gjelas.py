def cewek_nanya():
    print('cewek : kamu salah g?')

def respon():
    print('cowok : ')

def cek_jawaban_cowok (jawaban):
    if jawaban.startswith('iy'):
        return True
    else:
        return False
    
def main():
    while True:
        cewek_nanya()
        jawaban_cowo = respon
        if cek_jawaban_cowok(jawaban_cowo):
            break

main()