class SlotParkir:
    def __init__(self, nomor_slot, jenis_slot):
        self.nomor_slot = nomor_slot
        self.jenis_slot = jenis_slot
        self.__status = "KOSONG"
        self.__kendaraan = None

    @property
    def status(self):
        return self.__status

    @property
    def kendaraan(self):
        return self.__kendaraan

    def tersedia(self):
        return self.__status == "KOSONG"

    def isi(self, kendaraan):
        if self.tersedia():
            self.__kendaraan = kendaraan
            self.__status = "TERISI"
            return True
        return False

    def kosongkan(self):
        if not self.tersedia():
            self.__kendaraan = None
            self.__status = "KOSONG"
            return True
        return False