from datetime import datetime, timedelta
from models.penyewa import Penyewaan


class PenyewaanService:
    def __init__(self, penyewaan_repository, kendaraan_repository):
        self.__penyewaan_repository = penyewaan_repository
        self.__kendaraan_repository = kendaraan_repository

    # Membuat ID penyewaan secara otomatis
    def _buat_id_penyewaan(self):
        nomor = 1

        while True:
            id_penyewaan = f"S{nomor:03d}"

            if self.__penyewaan_repository.cari_by_id(id_penyewaan) is None:
                return id_penyewaan

            nomor += 1

    # Menyimpan perubahan penyewaan dan kendaraan
    def _simpan_perubahan(self, penyewaan, kendaraan, status_baru):
        status_lama = kendaraan.get_status_kendaraan()

        kendaraan.perbarui_status(status_baru)
        self.__kendaraan_repository.simpan(kendaraan)

        try:
            self.__penyewaan_repository.simpan(penyewaan)
        except Exception:
            # Mengembalikan status kendaraan jika penyimpanan gagal
            kendaraan.perbarui_status(status_lama)
            self.__kendaraan_repository.simpan(kendaraan)
            raise

    # Melakukan penyewaan kendaraan
    def sewa(self, pengguna, id_kendaraan, durasi):
        if pengguna.get_peran() != "PELANGGAN":
            raise ValueError("Hanya pelanggan yang dapat menyewa kendaraan")

        try:
            durasi = int(str(durasi))
        except (TypeError, ValueError):
            raise ValueError("Durasi sewa harus berupa bilangan bulat")

        if durasi <= 0:
            raise ValueError("Durasi sewa harus lebih dari 0")

        id_kendaraan = id_kendaraan.strip().upper()
        kendaraan = self.__kendaraan_repository.cari_by_id(id_kendaraan)

        if kendaraan is None:
            raise ValueError("Kendaraan tidak ditemukan")

        if not kendaraan.is_tersedia():
            raise ValueError("Kendaraan tidak tersedia untuk disewa")

        tanggal_sewa = datetime.now().replace(microsecond=0)
        tanggal_jatuh_tempo = tanggal_sewa + timedelta(hours=durasi)

        penyewaan = Penyewaan(
            id_penyewaan=self._buat_id_penyewaan(),
            id_pengguna=pengguna.get_id_pengguna(),
            id_kendaraan=id_kendaraan,
            tanggal_sewa=tanggal_sewa,
            tanggal_jatuh_tempo=tanggal_jatuh_tempo,
            durasi_sewa=durasi
        )

        penyewaan.hitung_total_sewa(kendaraan.get_tarif_per_jam())

        self._simpan_perubahan(penyewaan, kendaraan, "Disewa")

        return penyewaan

    # Mengembalikan kendaraan dan menghitung tagihan
    def kembalikan(self, pengguna, id_kendaraan):
        if pengguna.get_peran() != "PELANGGAN":
            raise ValueError("Hanya pelanggan yang dapat mengembalikan kendaraan")

        id_kendaraan = id_kendaraan.strip().upper()

        penyewaan = self.__penyewaan_repository.cari_penyewaan_aktif(
            pengguna.get_id_pengguna(),
            id_kendaraan
        )

        if penyewaan is None:
            raise ValueError("Penyewaan aktif milik pengguna tidak ditemukan")

        if penyewaan.get_tanggal_pengembalian() is None:
            penyewaan.catat_pengembalian(datetime.now().replace(microsecond=0))

        # Menggunakan tarif awal saat kendaraan disewa
        tarif = penyewaan.get_total_biaya_sewa() / penyewaan.get_durasi_sewa()

        penyewaan.hitung_total_pembayaran(tarif)

        return penyewaan

    # Menyelesaikan pembayaran dan penyewaan
    def bayar(self, pengguna, penyewaan, metode):
        if pengguna.get_peran() != "PELANGGAN":
            raise ValueError("Hanya pelanggan yang dapat melakukan pembayaran")

        if penyewaan.get_id_pengguna() != pengguna.get_id_pengguna():
            raise ValueError("Penyewaan bukan milik pengguna")

        # Memeriksa kembali data penyewaan dari repository
        data_aktif = self.__penyewaan_repository.cari_penyewaan_aktif(
            pengguna.get_id_pengguna(),
            penyewaan.get_id_kendaraan()
        )

        if data_aktif is None or data_aktif.get_id_penyewaan() != penyewaan.get_id_penyewaan():
            raise ValueError("Penyewaan tidak ditemukan atau sudah selesai")

        tanggal_pengembalian = penyewaan.get_tanggal_pengembalian()

        if tanggal_pengembalian is None:
            raise ValueError("Kendaraan belum dikembalikan")

        if tanggal_pengembalian > datetime.now():
            raise ValueError("Tanggal pengembalian tidak valid")

        if data_aktif.get_tanggal_pengembalian() is None:
            data_aktif.catat_pengembalian(tanggal_pengembalian)

        tarif = data_aktif.get_total_biaya_sewa() / data_aktif.get_durasi_sewa()

        data_aktif.hitung_total_pembayaran(tarif)

        kendaraan = self.__kendaraan_repository.cari_by_id(
            data_aktif.get_id_kendaraan()
        )

        if kendaraan is None:
            raise ValueError("Data kendaraan tidak ditemukan")

        if kendaraan.get_status_kendaraan() != "Disewa":
            raise ValueError("Status kendaraan tidak sesuai dengan penyewaan aktif")

        data_aktif.catat_pembayaran(metode)
        data_aktif.perbarui_status("Selesai")

        status_baru = "Tersedia" if kendaraan.get_kondisi() == "Baik" else "Tidak Tersedia"

        self._simpan_perubahan(data_aktif, kendaraan, status_baru)

        return data_aktif

    # Mengambil riwayat transaksi khusus admin
    def lihat_riwayat_transaksi(self, pengguna):
        if pengguna.get_peran() != "ADMIN":
            raise ValueError("Riwayat transaksi hanya dapat diakses oleh admin")

        return self.__penyewaan_repository.cari_transaksi_selesai()
