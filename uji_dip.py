
from models.kendaraan import (
    PembuatKendaraan,
    KendaraanFactory
)
from services.sistem_parkir import SistemParkir


# Membuat factory kendaraan.
class FactoryPengujian(PembuatKendaraan):
    def buat_kendaraan(self, jenis, plat_nomor):
        return None


# Mengirimkan factory melalui dependency injection.
factory = FactoryPengujian()
sistem = SistemParkir(factory)

# Memeriksa ketergantungan sistem.
print(
    "Menggunakan abstraksi:",
    isinstance(sistem.pembuat_kendaraan, PembuatKendaraan)
)

print(
    "Factory diterima:",
    isinstance(sistem.pembuat_kendaraan, FactoryPengujian)
)
