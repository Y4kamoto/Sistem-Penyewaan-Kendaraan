class Kendaraan():
    def __init__(self, id_kendaraan,jenis_kendaraan,merek,nama_kendaraan,tahun,kondisi,tarif_per_jam,status_kendaraan):
        self.__id_kendaraan    = id_kendaraan
        self.__jenis_kendaraan = jenis_kendaraan
        self.__merek           = merek
        self.__nama_kendaraan  = nama_kendaraan
        self.__kondisi         = kondisi
        self.__tahun           = tahun
        self.__status_kendaraan= status_kendaraan
        self.__tarif_per_jam   = tarif_per_jam

    # Getter
    def get_id_kendaraan(self):
        return self.__id_kendaraan
    def get_jenis_kendaraan(self):
        return self.__jenis_kendaraan
    def get_merek(self):
        return self.__merek
    def get_nama_kendaraan(self):
        return self.__nama_kendaraan
    def get_tahun(self):
        return self.__tahun
    def get_kondisi(self):
        return self.__kondisi
    def get_tarif_per_jam(self):
        return self.__tarif_per_jam
    def get_status_kendaraan(self):
        return self.__status_kendaraan

    # validasi agar status kendaraan Tersedia
    def is_tersedia(self):
        return self.__status_kendaraan == "Tersedia" and self.__kondisi == "Baik"

    def perbarui_kondisi (self, kondisi):
        # Validasi awal kondisi kendaraan
        if kondisi not in ["Baik", "Rusak", "Perawatan"]:
            raise ValueError("Kondisi kendaraan tidak valid")
        
        if self.__status_kendaraan == "Disewa":
            raise ValueError("Kondisi kendaraan tidak dapat diubah saat sedang disewa")

        self.__kondisi = kondisi

        # validasi status kendaraan berdasarkan kondisi
        if kondisi == "Baik":
            self.perbarui_status("Tersedia")
        else:
            self.perbarui_status("Tidak Tersedia")
        return self.__kondisi

    # validasi nilai status kendaraan
    def perbarui_status(self, status_kendaraan):
        if status_kendaraan not in ["Tersedia", "Disewa", "Tidak Tersedia"]:
            raise ValueError("Status kendaraan tidak valid")

        if status_kendaraan in ["Tersedia", "Disewa"] and self.__kondisi != "Baik":
            raise ValueError("Kendaraan tidak dalam kondisi baik, tidak dapat diubah statusnya menjadi Tersedia atau Disewa")

        self.__status_kendaraan = status_kendaraan
        return self.__status_kendaraan
