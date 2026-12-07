
from flask import Flask, render_template, request, redirect, url_for, flash

from models.kendaraan import KendaraanFactory
from models.slot_parkir import SlotParkir
from models.zona_parkir import ZonaParkir
from services.sistem_parkir import SistemParkir


# Membuat aplikasi web menggunakan framework Flask.
app = Flask(__name__)
app.secret_key = "sistem-parkir-kelompok-6"


# INTEGRATION dan DIP:
# Membuat factory kendaraan dan memberikannya
# kepada SistemParkir melalui dependency injection.
pembuat_kendaraan = KendaraanFactory()
sistem_parkir = SistemParkir(pembuat_kendaraan)


# Membuat zona parkir.
zona_a = ZonaParkir("A")
zona_b = ZonaParkir("B")


# Menambahkan slot khusus kendaraan motor.
zona_a.tambah_slot(SlotParkir("A1", "Motor"))
zona_a.tambah_slot(SlotParkir("A2", "Motor"))
zona_a.tambah_slot(SlotParkir("A3", "Motor"))


# Menambahkan slot khusus kendaraan mobil.
zona_b.tambah_slot(SlotParkir("B1", "Mobil"))
zona_b.tambah_slot(SlotParkir("B2", "Mobil"))
zona_b.tambah_slot(SlotParkir("B3", "Mobil"))


# Menghubungkan zona parkir dengan sistem parkir.
sistem_parkir.tambah_zona(zona_a)
sistem_parkir.tambah_zona(zona_b)


# ROUTING:
# Mengatur halaman utama untuk menampilkan data parkir.
@app.route("/")
def index():
    data_slot = sistem_parkir.ambil_data_slot()
    jumlah_kosong = sistem_parkir.hitung_slot_kosong()

    return render_template(
        "index.html",
        data_slot=data_slot,
        jumlah_kosong=jumlah_kosong
    )


# ROUTING:
# Mengatur proses ketika pengguna memasukkan kendaraan.
@app.route("/masuk", methods=["POST"])
def kendaraan_masuk():
    jenis = request.form.get("jenis", "")
    plat = request.form.get("plat", "")
    nomor_slot = request.form.get("nomor_slot", "")

    berhasil, pesan = sistem_parkir.kendaraan_masuk(
        jenis, plat, nomor_slot
    )

    # Menampilkan pesan berdasarkan hasil proses.
    flash(pesan, "success" if berhasil else "error")

    return redirect(url_for("index"))


# ROUTING:
# Mengatur proses ketika pengguna mengeluarkan kendaraan.
@app.route("/keluar", methods=["POST"])
def kendaraan_keluar():
    nomor_slot = request.form.get("nomor_slot", "")

    berhasil, pesan = sistem_parkir.kendaraan_keluar(nomor_slot)

    flash(pesan, "success" if berhasil else "error")

    return redirect(url_for("index"))


# Menjalankan aplikasi Flask ketika file dieksekusi langsung.
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    
