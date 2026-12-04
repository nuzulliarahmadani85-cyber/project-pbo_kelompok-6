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