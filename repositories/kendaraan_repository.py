from models.kendaraan import Kendaraan
from repositories.csv_repository import CsvRepository

class KendaraanRepository(CsvRepository):
    HEADER = [
        "id_kendaraan", "jenis_kendaraan", "merek", "nama_kendaraan",
        "tahun", "kondisi", "tarif_per_jam", "status_kendaraan",
    ]

    def __init__(self, nama_file="data_kendaraan.csv"):
        super().__init__(nama_file, self.HEADER)

    # Konversi baris CSV (dictionary) menjadi objek Kendaraan
    def _ke_objek(self, baris):
        return Kendaraan(
            baris["id_kendaraan"],
            baris["jenis_kendaraan"],
            baris["merek"],
            baris["nama_kendaraan"],
            int(baris["tahun"]),            # CSV menyimpan teks, ubah ke angka
            baris["kondisi"],
            int(baris["tarif_per_jam"]),
            baris["status_kendaraan"],
        )

    # Konversi objek Kendaraan menjadi baris CSV (dictionary)
    def _ke_baris(self, kendaraan):
        return {
            "id_kendaraan"    : kendaraan.get_id_kendaraan(),
            "jenis_kendaraan" : kendaraan.get_jenis_kendaraan(),
            "merek"           : kendaraan.get_merek(),
            "nama_kendaraan"  : kendaraan.get_nama_kendaraan(),
            "tahun"           : kendaraan.get_tahun(),
            "kondisi"         : kendaraan.get_kondisi(),
            "tarif_per_jam"   : kendaraan.get_tarif_per_jam(),
            "status_kendaraan": kendaraan.get_status_kendaraan(),
        }

    def semua(self):
        return [self._ke_objek(baris) for baris in self._baca_semua()]

    # Cari kendaraan berdasarkan ID
    def cari_by_id(self, id_kendaraan):
        baris = super().cari_by_id(id_kendaraan)
        if baris is None:
            return None
        return self._ke_objek(baris)
    def simpan(self, kendaraan):
        daftar     = self._baca_semua()
        baris_baru = self._ke_baris(kendaraan)

        for indeks, baris in enumerate(daftar):
            if baris["id_kendaraan"] == kendaraan.get_id_kendaraan():
                daftar[indeks] = baris_baru    # ID ditemukan, ganti dengan data terbaru
                self._tulis_semua(daftar)
                return

        daftar.append(baris_baru)            # ID tidak ditemukan, tambahkan sebagai data baru
        self._tulis_semua(daftar)
        
    def hapus(self, id_kendaraan):
        daftar = self._baca_semua()
        sisa = [baris for baris in daftar if baris["id_kendaraan"] != id_kendaraan]

        if len(sisa) == len(daftar):
            raise ValueError("Kendaraan tidak ditemukan")
        self._tulis_semua(sisa)