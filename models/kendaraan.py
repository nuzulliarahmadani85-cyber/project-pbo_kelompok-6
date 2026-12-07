
from abc import ABC, abstractmethod


# ABSTRACTION:
# Class Kendaraan menjadi dasar bagi seluruh jenis kendaraan.
class Kendaraan(ABC):
    def __init__(self, plat_nomor):
        self.plat_nomor = plat_nomor

    @abstractmethod
    def tampilkan_jenis(self):
        pass


# INHERITANCE dan POLYMORPHISM:
class Mobil(Kendaraan):
    def tampilkan_jenis(self):
        return "Mobil"


class Motor(Kendaraan):
    def tampilkan_jenis(self):
        return "Motor"


# DIP:
# Abstraksi untuk pembuat objek kendaraan.
class PembuatKendaraan(ABC):
    @abstractmethod
    def buat_kendaraan(self, jenis, plat_nomor):
        pass


# FACTORY:
# Mengelola pembuatan berbagai jenis kendaraan.
class KendaraanFactory(PembuatKendaraan):
    def __init__(self):
        self._daftar_jenis = {
            "mobil": Mobil,
            "motor": Motor
        }

    def daftarkan_jenis(self, nama, kelas_kendaraan):
        if not isinstance(nama, str) or not nama.strip():
            raise ValueError("Nama jenis kendaraan harus diisi.")

        if not isinstance(kelas_kendaraan, type):
            raise TypeError("Kelas kendaraan harus berupa class.")

        if not issubclass(kelas_kendaraan, Kendaraan):
            raise TypeError(
                "Kelas kendaraan harus merupakan turunan Kendaraan."
            )

        self._daftar_jenis[nama.strip().lower()] = kelas_kendaraan

    def buat_kendaraan(self, jenis, plat_nomor):
        if not isinstance(jenis, str):
            return None

        kelas_kendaraan = self._daftar_jenis.get(jenis.strip().lower())

        if kelas_kendaraan is None:
            return None

        return kelas_kendaraan(plat_nomor)
