
from abc import ABC, abstractmethod


# ABSTRACTION:
# Class Kendaraan merupakan class abstrak yang menjadi
# dasar untuk jenis kendaraan lainnya.
class Kendaraan(ABC):
    def __init__(self, plat_nomor):
        self.plat_nomor = plat_nomor

    # Method abstrak yang wajib diimplementasikan
    # oleh class turunannya.
    @abstractmethod
    def tampilkan_jenis(self):
        pass


# INHERITANCE:
# Class Mobil mewarisi atribut dan struktur dari Kendaraan.
class Mobil(Kendaraan):

    # POLYMORPHISM:
    # Mengimplementasikan method tampilkan_jenis()
    # dengan hasil khusus untuk kendaraan mobil.
    def tampilkan_jenis(self):
        return "Mobil"


# INHERITANCE:
# Class Motor mewarisi atribut dan struktur dari Kendaraan.
class Motor(Kendaraan):

    # POLYMORPHISM:
    # Method yang sama menghasilkan nilai berbeda
    # sesuai jenis kendaraan.
    def tampilkan_jenis(self):
        return "Motor"
