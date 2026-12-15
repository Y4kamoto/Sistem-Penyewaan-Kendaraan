from datetime import datetime

class Pembayaran:
    def __init__(self, status_pembayaran="Belum Dibayar", metode_pembayaran=None, tanggal_pembayaran=None):
        self.__status_pembayaran      = status_pembayaran
        self.__metode_pembayaran      = metode_pembayaran
        self.__tanggal_pembayaran     = tanggal_pembayaran

    # Getter
    def get_status_pembayaran(self):
        return self.__status_pembayaran
    def get_metode_pembayaran(self):
        return self.__metode_pembayaran
    def get_tanggal_pembayaran(self):
        return self.__tanggal_pembayaran

    #=========================================================
    def is_lunas(self):
        return self.__status_pembayaran == "Lunas"
    
    def catat_pembayaran(self, metode):
        if metode not in ["BCA", "Mandiri", "BRI"]:
            raise ValueError("Metode pembayaran tidak valid")

        if self.__status_pembayaran == "Lunas":             # validasi agar pembayaran tidak dicatat lebih dari sekali jika sudah lunas
            raise ValueError("Pembayaran sudah lunas, tidak dapat dicatat lagi")

        self.__metode_pembayaran  = metode
        self.__status_pembayaran  = "Lunas"
        self.__tanggal_pembayaran = datetime.now()          # mencatat tanggal pembayaran saat ini
        return self.__status_pembayaran