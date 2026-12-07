
# SRP (Single Responsibility Principle):
# Class ZonaParkir memiliki tanggung jawab khusus
# untuk mengelola slot-slot dalam satu zona parkir.
class ZonaParkir:
    def __init__(self, nama_zona):
        self.nama_zona = nama_zona

        # ASSOCIATION:
        # ZonaParkir menyimpan kumpulan objek SlotParkir
        # yang menjadi bagian dari zona tersebut.
        self.daftar_slot = []

    # Menambahkan objek slot parkir ke dalam zona.
    def tambah_slot(self, slot):
        self.daftar_slot.append(slot)

    # Mencari slot berdasarkan nomor slot.
    def cari_slot(self, nomor_slot):
        for slot in self.daftar_slot:
            if slot.nomor_slot == nomor_slot:
                return slot
        return None

    # Menampilkan informasi seluruh slot dalam zona.
    def tampilkan_slot(self):
        for slot in self.daftar_slot:
            print(
                f"Slot: {slot.nomor_slot} | "
                f"Jenis: {slot.jenis_slot} | "
                f"Status: {slot.status}"
            )

    # Menghitung jumlah slot yang masih kosong.
    def hitung_slot_kosong(self):
        jumlah = 0
        for slot in self.daftar_slot:
            if slot.tersedia():
                jumlah += 1
        return jumlah
