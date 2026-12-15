from datetime import datetime
from models.penyewa import Penyewaan
from models.pembayaran import Pembayaran
from repositories.csv_repository import CsvRepository


class PenyewaanRepository(CsvRepository):
    HEADER = [
        "id_penyewaan",
        "id_pengguna",
        "id_kendaraan",
        "tanggal_sewa",
        "tanggal_jatuh_tempo",
        "tanggal_pengembalian",
        "durasi_sewa",
        "total_biaya_sewa",
        "denda_keterlambatan",
        "total_pembayaran",
        "status_penyewaan",
        "status_pembayaran",
        "metode_pembayaran",
        "tanggal_pembayaran"
    ]

    def __init__(self, nama_file="data_penyewa.csv"):
        super().__init__(nama_file, self.HEADER)

    # Konversi teks CSV menjadi datetime
    def _ke_tanggal(self, nilai):
        if not nilai:
            return None

        return datetime.fromisoformat(nilai)

    # Konversi datetime menjadi teks CSV
    def _format_tanggal(self, tanggal):
        if tanggal is None:
            return ""

        return tanggal.isoformat(sep=" ", timespec="seconds")

    # Konversi dictionary menjadi objek Penyewaan
    def _ke_objek(self, baris):
        pembayaran = None

        if baris["status_pembayaran"] == "Lunas":
            pembayaran = Pembayaran(
                status_pembayaran=baris["status_pembayaran"],
                metode_pembayaran=baris["metode_pembayaran"],
                tanggal_pembayaran=self._ke_tanggal(baris["tanggal_pembayaran"])
            )

        return Penyewaan(
            id_penyewaan=baris["id_penyewaan"],
            id_pengguna=baris["id_pengguna"],
            id_kendaraan=baris["id_kendaraan"],
            tanggal_sewa=self._ke_tanggal(baris["tanggal_sewa"]),
            tanggal_jatuh_tempo=self._ke_tanggal(baris["tanggal_jatuh_tempo"]),
            durasi_sewa=int(baris["durasi_sewa"]),
            tanggal_pengembalian=self._ke_tanggal(baris["tanggal_pengembalian"]),
            total_biaya_sewa=float(baris["total_biaya_sewa"] or 0),
            denda_keterlambatan=float(baris["denda_keterlambatan"] or 0),
            total_pembayaran=float(baris["total_pembayaran"] or 0),
            status_penyewaan=baris["status_penyewaan"],
            pembayaran=pembayaran
        )

    # Konversi objek Penyewaan menjadi dictionary
    def _ke_baris(self, penyewaan):
        pembayaran = penyewaan.get_pembayaran()

        return {
            "id_penyewaan"          : penyewaan.get_id_penyewaan(),
            "id_pengguna"           : penyewaan.get_id_pengguna(),
            "id_kendaraan"          : penyewaan.get_id_kendaraan(),
            "tanggal_sewa"          : self._format_tanggal(penyewaan.get_tanggal_sewa()),
            "tanggal_jatuh_tempo"   : self._format_tanggal(penyewaan.get_tanggal_jatuh_tempo()),
            "tanggal_pengembalian"  : self._format_tanggal(penyewaan.get_tanggal_pengembalian()),
            "durasi_sewa"           : penyewaan.get_durasi_sewa(),
            "total_biaya_sewa"      : penyewaan.get_total_biaya_sewa(),
            "denda_keterlambatan"   : penyewaan.get_denda_keterlambatan(),
            "total_pembayaran"      : penyewaan.get_total_pembayaran(),
            "status_penyewaan"      : penyewaan.get_status_penyewaan(),
            "status_pembayaran"     : pembayaran.get_status_pembayaran() if pembayaran else "Belum Dibayar",
            "metode_pembayaran"     : pembayaran.get_metode_pembayaran() if pembayaran else "",
            "tanggal_pembayaran"    : self._format_tanggal(pembayaran.get_tanggal_pembayaran()) if pembayaran else ""
        }

    # Mencari penyewaan berdasarkan ID
    def cari_by_id(self, id_penyewaan):
        baris = super().cari_by_id(id_penyewaan)

        if baris is None:
            return None

        return self._ke_objek(baris)

    # Mengambil seluruh penyewaan milik pengguna
    def cari_by_pengguna(self, id_pengguna):
        return [
            self._ke_objek(baris)
            for baris in self._baca_semua()
            if baris["id_pengguna"] == id_pengguna
        ]

    # Mencari penyewaan aktif milik pengguna
    def cari_penyewaan_aktif(self, id_pengguna, id_kendaraan):
        for baris in self._baca_semua():
            if (
                baris["id_pengguna"] == id_pengguna
                and baris["id_kendaraan"] == id_kendaraan
                and baris["status_penyewaan"] == "Berlangsung"
            ):
                return self._ke_objek(baris)

        return None

    # Menambahkan atau memperbarui data penyewaan
    def simpan(self, penyewaan):
        daftar = self._baca_semua()

        for indeks, baris in enumerate(daftar):
            if baris["id_penyewaan"] == penyewaan.get_id_penyewaan():
                daftar[indeks] = self._ke_baris(penyewaan)
                self._tulis_semua(daftar)
                return

        daftar.append(self._ke_baris(penyewaan))
        self._tulis_semua(daftar)

    # Mengambil riwayat transaksi yang selesai
    def cari_transaksi_selesai(self):
        return [
            self._ke_objek(baris)
            for baris in self._baca_semua()
            if (
                baris["status_penyewaan"] == "Selesai"
                and baris["status_pembayaran"] == "Lunas"
            )
        ]