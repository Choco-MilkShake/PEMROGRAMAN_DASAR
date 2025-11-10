class SaldoTidakCukupError(Exception):
    def __init__(self, pesan, sisa_saldo):
        self.sisa_saldo = sisa_saldo
        self.pesan = pesan
        super().__init__(pesan)

class SaldoInputNegative(Exception):
    def __init__(self, pesan, sisa_saldo):
        self.sisa_saldo = sisa_saldo
        self.pesan = pesan
        super().__init__(pesan)


try:
    saldo_awal = float(input('Input jumlah saldo awal yang ingin anda masukkan : '))
    saldo = saldo_awal
    narik_saldo = float(input('Input jumlah saldo yang ingin anda tarik : '))
    if narik_saldo > saldo_awal:
        raise SaldoTidakCukupError('Saldo yang anda tarik melebihi jumlah saldo awal', saldo_awal)
    elif narik_saldo < 0:
        raise SaldoInputNegative('Anda tidak dapat memasukkan angka negatif', saldo_awal)
    saldo = saldo - narik_saldo
except SaldoTidakCukupError as a:
    print(a.pesan)
except SaldoInputNegative as n:
    print(n.pesan)
else :
    print(f'Penarikan saldo sebesar {narik_saldo} berhasil dilakukan')
finally:
    print(f'Sisa saldo anda adalah {saldo}')