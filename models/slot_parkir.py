
class SlotParkir:
    # CONSTRUCTOR:
    # Menginisialisasi nomor slot, jenis slot, status,
    # dan kendaraan yang menempati slot.
    def __init__(self, nomor_slot, jenis_slot):
        self.nomor_slot = nomor_slot
        self.jenis_slot = jenis_slot

        # ENCAPSULATION:
        # Atribut menggunakan double underscore agar
        # tidak diakses langsung dari luar class.
        self.__status = "KOSONG"
        self.__kendaraan = None

    # PROPERTY:
    # Memberikan akses untuk membaca status slot
    # tanpa mengubah atribut internal secara langsung.
    @property
    def status(self):
        return self.__status

    # PROPERTY:
    # Memberikan akses untuk membaca data kendaraan.
    @property
    def kendaraan(self):
        return self.__kendaraan

    # Memeriksa apakah slot masih tersedia.
    def tersedia(self):
        return self.__status == "KOSONG"

    # Mengisi slot dengan kendaraan jika masih tersedia.
    def isi(self, kendaraan):
        if self.tersedia():
            self.__kendaraan = kendaraan
            self.__status = "TERISI"
            return True
        return False

    # Mengosongkan slot jika sebelumnya sudah terisi.
    def kosongkan(self):
        if not self.tersedia():
            self.__kendaraan = None
            self.__status = "KOSONG"
            return True
        return False
