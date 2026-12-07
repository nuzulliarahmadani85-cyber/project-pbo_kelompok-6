
from models.kendaraan import (
    Kendaraan,
    KendaraanFactory
)


# Membuat jenis kendaraan baru tanpa mengubah SistemParkir.
class Bus(Kendaraan):
    def tampilkan_jenis(self):
        return "Bus"


# Membuat objek factory.
factory = KendaraanFactory()

# Mendaftarkan jenis kendaraan baru.
factory.daftarkan_jenis("bus", Bus)

# Membuat objek Bus melalui factory.
kendaraan = factory.buat_kendaraan(
    "bus", "BH 1234 XX"
)

# Menampilkan hasil pengujian.
print("Jenis kendaraan:", kendaraan.tampilkan_jenis())
print("Plat nomor:", kendaraan.plat_nomor)

