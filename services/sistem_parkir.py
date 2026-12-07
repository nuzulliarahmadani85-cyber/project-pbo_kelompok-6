
from models.kendaraan import Mobil, Motor
from models.zona_parkir import ZonaParkir


# SRP (Single Responsibility Principle):
# Class SistemParkir mengelola proses utama operasional parkir.
class SistemParkir:
    def __init__(self):
        self.daftar_zona = []

    # Menambahkan zona parkir ke dalam sistem.
    def tambah_zona(self, zona):
        self.daftar_zona.append(zona)

    # Mencari slot berdasarkan nomor slot di seluruh zona.
    def cari_slot(self, nomor_slot):
        for zona in self.daftar_zona:
            slot = zona.cari_slot(nomor_slot)
            if slot:
                return slot
        return None

    # Mengambil data slot untuk ditampilkan pada halaman web.
    def ambil_data_slot(self):
        data = []

        for zona in self.daftar_zona:
            for slot in zona.daftar_slot:
                data.append({
                    "zona": zona.nama_zona,
                    "nomor_slot": slot.nomor_slot,
                    "jenis": slot.jenis_slot,
                    "status": slot.status,
                    "plat_nomor": (
                        slot.kendaraan.plat_nomor
                        if slot.kendaraan else "-"
                    )
                })

        return data

    # Menghitung total slot kosong dari seluruh zona.
    def hitung_slot_kosong(self):
        total = 0

        for zona in self.daftar_zona:
            total += zona.hitung_slot_kosong()

        return total

    # Memproses kendaraan yang akan masuk ke area parkir.
    def kendaraan_masuk(self, jenis, plat, nomor_slot):
        # VALIDATION:
        # Membersihkan dan memeriksa data yang dimasukkan.
        jenis = jenis.strip().lower()
        plat = plat.strip()
        nomor_slot = nomor_slot.strip().upper()

        if jenis not in ["mobil", "motor"]:
            return False, "Jenis kendaraan tidak valid."

        if not plat:
            return False, "Plat nomor harus diisi."

        slot = self.cari_slot(nomor_slot)

        if slot is None:
            return False, "Slot tidak ditemukan."

        if slot.jenis_slot.lower() != jenis:
            return False, "Jenis kendaraan tidak sesuai."

        if not slot.tersedia():
            return False, "Slot sudah terisi."

        # Membuat objek sesuai jenis kendaraan.
        if jenis == "mobil":
            kendaraan = Mobil(plat)
        else:
            kendaraan = Motor(plat)

        slot.isi(kendaraan)

        return True, "Kendaraan berhasil masuk."

    # Memproses kendaraan yang akan keluar dari area parkir.
    def kendaraan_keluar(self, nomor_slot):
        nomor_slot = nomor_slot.strip().upper()
        slot = self.cari_slot(nomor_slot)

        if slot is None:
            return False, "Slot tidak ditemukan."

        if slot.tersedia():
            return False, "Slot masih kosong."

        # ABSTRACTION:
        # Memanggil method kendaraan tanpa perlu mengetahui
        # detail implementasi masing-masing jenis kendaraan.
        jenis = slot.kendaraan.tampilkan_jenis()
        plat = slot.kendaraan.plat_nomor

        slot.kosongkan()

        return True, (
            f"{jenis} dengan plat nomor {plat} berhasil keluar."
        )