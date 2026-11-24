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

class SlotParkir:

    def __init__(self, nomor_slot, jenis_slot):
        self.nomor_slot = nomor_slot
        self.jenis_slot = jenis_slot
        self.status = "KOSONG"
        self.kendaraan = None

    def tersedia(self):
        return self.status == "KOSONG"

    def isi(self, kendaraan):
        self.kendaraan = kendaraan
        self.status = "TERISI"

    def kosongkan(self):
        self.kendaraan = None
        self.status = "KOSONG"

class ZonaParkir:

    def __init__(self, nama_zona):
        self.nama_zona = nama_zona
        self.daftar_slot = []

    def tambah_slot(self, slot):
        self.daftar_slot.append(slot)

    def cari_slot(self, nomor_slot):
        for slot in self.daftar_slot:
            if slot.nomor_slot == nomor_slot:
                return slot
        return None

    def tampilkan_slot(self):
        for slot in self.daftar_slot:
            print(
                f"Slot: {slot.nomor_slot} | "
                f"Jenis: {slot.jenis_slot} | "
                f"Status: {slot.status}"
            )

    def hitung_slot_kosong(self):
        jumlah = 0

        for slot in self.daftar_slot:
            if slot.tersedia():
                jumlah += 1

        return jumlah

class SistemParkir:

    def __init__(self):
        self.daftar_zona = []

    def tambah_zona(self, zona):
        self.daftar_zona.append(zona)

    def cari_slot(self, nomor_slot):
        for zona in self.daftar_zona:
            slot = zona.cari_slot(nomor_slot)

            if slot:
                return slot

        return None

    def tampilkan_ketersediaan(self):
        print("\n===== DATA SLOT PARKIR =====")

        for zona in self.daftar_zona:
            print(f"\nZona {zona.nama_zona}")
            zona.tampilkan_slot()

            print(
                f"Jumlah slot kosong: "
                f"{zona.hitung_slot_kosong()}"
            )

    def kendaraan_masuk(self):

        jenis = input("Jenis kendaraan (Mobil/Motor): ")
        plat = input("Plat nomor: ")
        nomor_slot = input("Nomor slot: ")

        slot = self.cari_slot(nomor_slot)

        if slot is None:
            print("Slot tidak ditemukan.")
            return

        if slot.jenis_slot.lower() != jenis.lower():
            print("Jenis kendaraan tidak sesuai.")
            return

        if not slot.tersedia():
            print("Slot sudah terisi.")
            return

        if jenis.lower() == "mobil":
            kendaraan = Mobil(plat)
        elif jenis.lower() == "motor":
            kendaraan = Motor(plat)
        else:
            print("Jenis kendaraan tidak valid.")
            return

        slot.isi(kendaraan)

        print("Kendaraan berhasil masuk.")

    def kendaraan_keluar(self):

        nomor_slot = input("Masukkan nomor slot: ")

        slot = self.cari_slot(nomor_slot)

        if slot is None:
            print("Slot tidak ditemukan.")
            return

        if slot.tersedia():
            print("Slot masih kosong.")
            return

        print(
            f"Kendaraan {slot.kendaraan.plat_nomor} "
            f"berhasil keluar."
        )

        slot.kosongkan()

class AplikasiParkir:

    def __init__(self):

        self.sistem_parkir = SistemParkir()

        zona_a = ZonaParkir("A")
        zona_b = ZonaParkir("B")

        zona_a.tambah_slot(SlotParkir("A1", "Motor"))
        zona_a.tambah_slot(SlotParkir("A2", "Motor"))
        zona_a.tambah_slot(SlotParkir("A3", "Motor"))

        zona_b.tambah_slot(SlotParkir("B1", "Mobil"))
        zona_b.tambah_slot(SlotParkir("B2", "Mobil"))
        zona_b.tambah_slot(SlotParkir("B3", "Mobil"))

        self.sistem_parkir.tambah_zona(zona_a)
        self.sistem_parkir.tambah_zona(zona_b)

    def tampilkan_menu(self):

        print("\n===== SISTEM PARKIR =====")
        print("1. Lihat Slot Parkir")
        print("2. Kendaraan Masuk")
        print("3. Kendaraan Keluar")
        print("4. Keluar")

    def proses_pilihan(self, pilihan):

        if pilihan == "1":
            self.sistem_parkir.tampilkan_ketersediaan()

        elif pilihan == "2":
            self.sistem_parkir.kendaraan_masuk()

        elif pilihan == "3":
            self.sistem_parkir.kendaraan_keluar()

        elif pilihan == "4":
            print("Terima kasih.")
            return False

        else:
            print("Pilihan tidak valid.")

        return True

    def jalankan(self):

        jalan = True

        while jalan:
            self.tampilkan_menu()

            pilihan = input("Pilih menu: ")

            jalan = self.proses_pilihan(pilihan)

if __name__ == "__main__":

    aplikasi = AplikasiParkir()
    aplikasi.jalankan()

# update pengujian workflow
