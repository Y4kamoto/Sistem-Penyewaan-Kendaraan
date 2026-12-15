from datetime import datetime
from models.kendaraan import Kendaraan


class KendaraanService:
    def __init__(self, kendaraan_repository, penyewaan_repository):
        self.__kendaraan_repository = kendaraan_repository
        self.__penyewaan_repository = penyewaan_repository

    # Mengambil kendaraan yang tersedia
    def daftar_tersedia(self):
        return [
            kendaraan for kendaraan in self.__kendaraan_repository.semua()
            if kendaraan.is_tersedia()
        ]

    # Mengambil semua kendaraan
    def daftar_semua(self):
        return self.__kendaraan_repository.semua()

    # Validasi informasi kendaraan
    def _validasi_data(self, data):
        for kolom in ["jenis_kendaraan", "merek", "nama_kendaraan"]:
            if not data[kolom].strip():
                raise ValueError(f"{kolom} tidak boleh kosong")

        try:
            tahun = int(str(data["tahun"]))
            tarif = int(str(data["tarif_per_jam"]))
        except (ValueError, TypeError):
            raise ValueError("Tahun dan tarif harus berupa bilangan bulat")

        if tahun < 1900 or tahun > datetime.now().year:
            raise ValueError("Tahun kendaraan tidak valid")

        if tarif <= 0:
            raise ValueError("Tarif per jam harus lebih dari 0")

        if data["kondisi"] not in ["Baik", "Rusak", "Perawatan"]:
            raise ValueError("Kondisi kendaraan tidak valid")

        return tahun, tarif

    # Menambahkan kendaraan baru
    def tambah_data_kendaraan(self, data_kendaraan):
        id_kendaraan = data_kendaraan["id_kendaraan"].strip().upper()

        if not id_kendaraan:
            raise ValueError("ID kendaraan tidak boleh kosong")

        if self.__kendaraan_repository.cari_by_id(id_kendaraan) is not None:
            raise ValueError("ID kendaraan sudah digunakan")

        tahun, tarif = self._validasi_data(data_kendaraan)

        kondisi = data_kendaraan["kondisi"]
        status = "Tersedia" if kondisi == "Baik" else "Tidak Tersedia"

        kendaraan = Kendaraan(
            id_kendaraan,
            data_kendaraan["jenis_kendaraan"].strip(),
            data_kendaraan["merek"].strip(),
            data_kendaraan["nama_kendaraan"].strip(),
            tahun,
            kondisi,
            tarif,
            status
        )

        self.__kendaraan_repository.simpan(kendaraan)

        return kendaraan

    # Memperbarui informasi kendaraan
    def perbarui_data_kendaraan(self, id, data):
        kendaraan = self.__kendaraan_repository.cari_by_id(id)

        if kendaraan is None:
            raise ValueError("Kendaraan tidak ditemukan")

        if kendaraan.get_status_kendaraan() == "Disewa":
            raise ValueError("Kendaraan sedang disewa dan tidak dapat diperbarui")

        # Menggunakan data lama jika tidak ada perubahan
        data_baru = {
            "jenis_kendaraan": data.get("jenis_kendaraan", kendaraan.get_jenis_kendaraan()),
            "merek": data.get("merek", kendaraan.get_merek()),
            "nama_kendaraan": data.get("nama_kendaraan", kendaraan.get_nama_kendaraan()),
            "tahun": data.get("tahun", kendaraan.get_tahun()),
            "kondisi": data.get("kondisi", kendaraan.get_kondisi()),
            "tarif_per_jam": data.get("tarif_per_jam", kendaraan.get_tarif_per_jam())
        }

        tahun, tarif = self._validasi_data(data_baru)

        kendaraan_baru = Kendaraan(
            kendaraan.get_id_kendaraan(),
            data_baru["jenis_kendaraan"].strip(),
            data_baru["merek"].strip(),
            data_baru["nama_kendaraan"].strip(),
            tahun,
            kendaraan.get_kondisi(),
            tarif,
            kendaraan.get_status_kendaraan()
        )

        # Memperbarui kondisi sekaligus menyesuaikan status
        if "kondisi" in data:
            kendaraan_baru.perbarui_kondisi(data_baru["kondisi"])

        self.__kendaraan_repository.simpan(kendaraan_baru)

        return kendaraan_baru

    # Menghapus kendaraan
    def hapus(self, id):
        kendaraan = self.__kendaraan_repository.cari_by_id(id)

        if kendaraan is None:
            raise ValueError("Kendaraan tidak ditemukan")

        if kendaraan.get_status_kendaraan() == "Disewa":
            raise ValueError("Kendaraan sedang disewa")

        # Memastikan kendaraan tidak memiliki riwayat transaksi
        for penyewaan in self.__penyewaan_repository.cari_transaksi_selesai():
            if penyewaan.get_id_kendaraan() == id:
                raise ValueError("Kendaraan memiliki riwayat transaksi dan tidak dapat dihapus")

        self.__kendaraan_repository.hapus(id)
