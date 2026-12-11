
from models.kendaraan import PembuatKendaraan
from models.zona_parkir import ZonaParkir


# SRP (Single Responsibility Principle):
# SistemParkir mengelola proses utama operasional parkir.
class SistemParkir:
    # DIP (Dependency Inversion Principle):
    # SistemParkir menerima abstraksi pembuat kendaraan.
    def __init__(self, pembuat_kendaraan: PembuatKendaraan):
        self.daftar_zona = []
        self.pembuat_kendaraan = pembuat_kendaraan

    def tambah_zona(self, zona):
        self.daftar_zona.append(zona)

    def cari_slot(self, nomor_slot):
        for zona in self.daftar_zona:
            slot = zona.cari_slot(nomor_slot)
            if slot:
                return slot
        return None

    # Mencari slot yang sedang ditempati plat nomor tertentu.
    # Spasi dan huruf besar/kecil diabaikan saat membandingkan.
    def cari_slot_berdasarkan_plat(self, plat):
        dicari = "".join(plat.split()).upper()

        for zona in self.daftar_zona:
            for slot in zona.daftar_slot:
                if slot.kendaraan:
                    terparkir = "".join(slot.kendaraan.plat_nomor.split()).upper()
                    if terparkir == dicari:
                        return slot

        return None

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

    def hitung_slot_kosong(self):
        total = 0

        for zona in self.daftar_zona:
            total += zona.hitung_slot_kosong()

        return total

    # Memproses kendaraan masuk.
    def kendaraan_masuk(self, jenis, plat, nomor_slot):
        # VALIDATION:
        # Memastikan seluruh input berupa teks.
        if not all(
            isinstance(data, str)
            for data in (jenis, plat, nomor_slot)
        ):
            return False, "Data kendaraan tidak valid."

        jenis = jenis.strip().lower()
        plat = " ".join(plat.split()).upper()
        nomor_slot = nomor_slot.strip().upper()

        if not jenis:
            return False, "Jenis kendaraan harus diisi."

        if not plat:
            return False, "Plat nomor harus diisi."

        if not nomor_slot:
            return False, "Nomor slot harus diisi."

        # VALIDATION:
        # Satu plat nomor hanya boleh menempati satu slot.
        slot_lama = self.cari_slot_berdasarkan_plat(plat)

        if slot_lama is not None:
            return False, (
                f"Plat nomor {plat} sudah parkir di slot "
                f"{slot_lama.nomor_slot}."
            )
            
        slot = self.cari_slot(nomor_slot)

        if slot is None:
            return False, "Slot tidak ditemukan."

        if slot.jenis_slot.lower() != jenis:
            return False, "Jenis kendaraan tidak sesuai."

        if not slot.tersedia():
            return False, "Slot sudah terisi."

        # OCP dan DIP:
        # Pembuatan kendaraan diserahkan ke factory.
        kendaraan = self.pembuat_kendaraan.buat_kendaraan(
            jenis, plat
        )

        if kendaraan is None:
            return False, "Jenis kendaraan tidak valid."

        if not slot.isi(kendaraan):
            return False, "Slot gagal diisi."

        return True, "Kendaraan berhasil masuk."

    # Memproses kendaraan keluar.
    def kendaraan_keluar(self, nomor_slot):
        if not isinstance(nomor_slot, str):
            return False, "Nomor slot tidak valid."

        nomor_slot = nomor_slot.strip().upper()

        if not nomor_slot:
            return False, "Nomor slot harus diisi."

        slot = self.cari_slot(nomor_slot)

        if slot is None:
            return False, "Slot tidak ditemukan."

        if slot.tersedia():
            return False, "Slot masih kosong."

        jenis = slot.kendaraan.tampilkan_jenis()
        plat = slot.kendaraan.plat_nomor

        slot.kosongkan()

        return True, (
            f"{jenis} dengan plat nomor {plat} berhasil keluar."
        )
