from datetime import datetime       # formatnya : YYYY-MM-DD HH:MM
from models.pembayaran import Pembayaran

class Penyewaan:
    def __init__(self, id_penyewaan, id_pengguna, id_kendaraan, tanggal_sewa, tanggal_jatuh_tempo, durasi_sewa,
                 tanggal_pengembalian=None, total_biaya_sewa=0, denda_keterlambatan=0, total_pembayaran=0, status_penyewaan="Berlangsung", pembayaran=None):

        if not isinstance(tanggal_sewa, datetime) or not isinstance(tanggal_jatuh_tempo, datetime):
            raise TypeError ("Tanggal sewa dan tanggal jatuh tempo harus berupa datetime")
        if durasi_sewa <= 0:
            raise ValueError ("Durasi sewa harus lebih dari 0")
        if tanggal_jatuh_tempo <= tanggal_sewa:
            raise ValueError ("Tanggal jatuh tempo tidak boleh lebih awal dari tanggal sewa")

        self.__id_penyewaan        = id_penyewaan
        self.__id_pengguna         = id_pengguna
        self.__id_kendaraan        = id_kendaraan
        self.__tanggal_sewa        = tanggal_sewa
        self.__tanggal_jatuh_tempo = tanggal_jatuh_tempo
        self.__durasi_sewa         = durasi_sewa
        self.__tanggal_pengembalian= tanggal_pengembalian
        self.__total_biaya_sewa    = total_biaya_sewa
        self.__denda_keterlambatan = denda_keterlambatan
        self.__total_pembayaran    = total_pembayaran
        self.__status_penyewaan    = status_penyewaan
        self.__pembayaran          = pembayaran

    # Getter
    def get_id_penyewaan(self):
        return self.__id_penyewaan
    def get_id_pengguna(self):
        return self.__id_pengguna
    def get_id_kendaraan(self):
        return self.__id_kendaraan
    def get_tanggal_sewa(self):
        return self.__tanggal_sewa
    def get_tanggal_jatuh_tempo(self):
        return self.__tanggal_jatuh_tempo
    def get_durasi_sewa(self):
        return self.__durasi_sewa
    def get_tanggal_pengembalian(self):
        return self.__tanggal_pengembalian
    def get_total_biaya_sewa(self):
        return self.__total_biaya_sewa
    def get_denda_keterlambatan(self):
        return self.__denda_keterlambatan
    def get_total_pembayaran(self):
        return self.__total_pembayaran
    def get_status_penyewaan(self):
        return self.__status_penyewaan

    #=========================================================

    def hitung_total_sewa(self, tarif):
        if tarif < 0:
            raise ValueError ("Tarif per jam tidak boleh negatif")

        self.__total_biaya_sewa = tarif * self.__durasi_sewa    # menghitung total biaya sewa berdasarkan tarif per jam dan durasi sewa
        return self.__total_biaya_sewa

    def hitung_total_pembayaran(self, tarif):
        if self.__tanggal_pengembalian is None:
            raise ValueError ("Tanggal pengembalian belum dicatat, total pembayaran tidak dapat dihitung")

        if tarif < 0:
            raise ValueError ("Tarif sewa tidak boleh negatif")

        selisih = self.__tanggal_pengembalian - self.__tanggal_jatuh_tempo

        if selisih.total_seconds() > 0:    # jika kendaraan dikembalikan lebih lambat dari tanggal jatuh tempo
            menit_terlambat = selisih.total_seconds() / 60
            self.__denda_keterlambatan = round((tarif / 60) * menit_terlambat)    # menghitung denda keterlambatan berdasarkan tarif per jam dan menit keterlambatan
        else:
            self.__denda_keterlambatan = 0

        self.__total_pembayaran = self.__total_biaya_sewa + self.__denda_keterlambatan
        return self.__total_pembayaran

    def catat_pengembalian(self, tanggal):
        if self.__status_penyewaan != "Berlangsung":
            raise ValueError("Penyewaan tidak sedang berlangsung")

        if not isinstance(tanggal, datetime):
            raise TypeError("Tanggal pengembalian harus berupa datetime")

        if tanggal < self.__tanggal_sewa:
            raise ValueError("Tanggal pengembalian tidak boleh lebih awal dari tanggal sewa")

        if self.__tanggal_pengembalian is not None:
            raise ValueError("Tanggal pengembalian sudah tercatat sebelumnya")

        self.__tanggal_pengembalian = tanggal
        return self.__tanggal_pengembalian

    def perbarui_status(self, status):
        if status not in ["Berlangsung", "Selesai"]:
            raise ValueError ("Status penyewaan tidak valid")
        if self.__status_penyewaan == "Selesai":
            raise ValueError ("Status penyewaan sudah selesai")
        if status == "Selesai":
            if self.__pembayaran is None or not self.__pembayaran.is_lunas():
                raise ValueError ("Pembayaran belum lunas")

        self.__status_penyewaan = status
        return self.__status_penyewaan

    def get_pembayaran(self):
        return self.__pembayaran

    def catat_pembayaran(self, metode):
        if self.__status_penyewaan != "Berlangsung":
            raise ValueError ("Penyewaan tidak sedang berlangsung")
        if self.__tanggal_pengembalian  is None:
            raise ValueError ("Kendaraan belum dikembalikan")
        if self.__pembayaran is not None and self.__pembayaran.is_lunas():
            raise ValueError ("Pembayaran sudah lunas dan dicatat sebelumnya")

        pembayaran = Pembayaran()
        pembayaran.catat_pembayaran(metode)

        self.__pembayaran = pembayaran
        return self.__pembayaran