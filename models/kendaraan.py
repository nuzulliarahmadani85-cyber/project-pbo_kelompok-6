from abc import ABC, abstractmethod


class Kendaraan(ABC):
    def __init__(self, plat_nomor):
        self.plat_nomor = plat_nomor

    @abstractmethod
    def tampilkan_jenis(self):
        pass


class Mobil(Kendaraan):
    def tampilkan_jenis(self):
        return "Mobil"


class Motor(Kendaraan):
    def tampilkan_jenis(self):
        return "Motor"