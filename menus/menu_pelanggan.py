import os

def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")

class MenuPelanggan:
    METODE_PEMBAYARAN = {
        "1": ("BCA", "0000000001"),
        "2": ("BRI", "0000000002"),
        "3": ("Mandiri", "0000000003")
    }

    def __init__(self, pengguna, kendaraan_service, penyewaan_service):
        if pengguna.get_peran() != "PELANGGAN":
            raise ValueError("Menu ini hanya dapat diakses oleh pelanggan")

        self.__pengguna = pengguna
        self.__kendaraan_service = kendaraan_service
        self.__penyewaan_service = penyewaan_service

    # Menu utama pelanggan
    def jalankan(self):
        while True:
            bersihkan_layar()

            print("========== MENU PELANGGAN ==========")
            print(f"Selamat datang, {self.__pengguna.get_nama_lengkap()}")
            print("1. Lihat Kendaraan Tersedia")
            print("2. Sewa Kendaraan")
            print("3. Kembalikan Kendaraan")
            print("0. Logout")
            print("====================================")

            pilihan = input("Pilih menu: ").strip()

            bersihkan_layar()

            try:
                if pilihan == "1":
                    self._lihat_kendaraan()

                elif pilihan == "2":
                    if self._pilih_kendaraan() is False:
                        continue

                elif pilihan == "3":
                    if self._kembalikan_kendaraan() is False:
                        continue

                elif pilihan == "0":
                    print("Berhasil logout")
                    break

                else:
                    print("Pilihan tidak valid")

            except (ValueError, TypeError, OSError) as e:
                print(f"Error: {e}")

            input("\nTekan Enter untuk kembali ke menu...")

    # Menampilkan kendaraan yang tersedia
    def _lihat_kendaraan(self):
        daftar = self.__kendaraan_service.daftar_tersedia()

        if not daftar:
            print("Tidak ada kendaraan yang tersedia")
            return daftar

        print("======= KENDARAAN TERSEDIA =======")

        for kendaraan in daftar:
            print(f"ID        : {kendaraan.get_id_kendaraan()}")
            print(f"Jenis     : {kendaraan.get_jenis_kendaraan()}")
            print(f"Merek     : {kendaraan.get_merek()}")
            print(f"Nama      : {kendaraan.get_nama_kendaraan()}")
            print(f"Tahun     : {kendaraan.get_tahun()}")
            print(f"Kondisi   : {kendaraan.get_kondisi()}")
            print(f"Tarif/Jam : {self._rupiah(kendaraan.get_tarif_per_jam())}")
            print("-----------------------------------")

        return daftar

    # Memilih dan menyewa kendaraan
    def _pilih_kendaraan(self):
        daftar = self._lihat_kendaraan()

        if not daftar:
            return

        print("\n========== SEWA KENDARAAN ==========")

        id_kendaraan = input("Masukkan ID kendaraan (0 untuk batal): ").strip().upper()

        if id_kendaraan == "0":
            return False

        bersihkan_layar()

        print("========== SEWA KENDARAAN ==========")
        print(f"ID Kendaraan: {id_kendaraan}")

        durasi = input("Masukkan durasi sewa (jam): ").strip()

        penyewaan = self.__penyewaan_service.sewa(
            self.__pengguna,
            id_kendaraan,
            durasi
        )

        bersihkan_layar()

        print("========== PENYEWAAN BERHASIL ==========")
        print(f"ID Penyewaan        : {penyewaan.get_id_penyewaan()}")
        print(f"ID Kendaraan        : {penyewaan.get_id_kendaraan()}")
        print(f"Tanggal Sewa        : {penyewaan.get_tanggal_sewa()}")
        print(f"Tanggal Jatuh Tempo : {penyewaan.get_tanggal_jatuh_tempo()}")
        print(f"Durasi Sewa         : {penyewaan.get_durasi_sewa()} jam")
        print(f"Biaya Sewa          : {self._rupiah(penyewaan.get_total_biaya_sewa())}")
        print("========================================")

    # Mengembalikan kendaraan
    def _kembalikan_kendaraan(self):
        print("======= PENGEMBALIAN KENDARAAN =======")

        id_kendaraan = input("Masukkan ID kendaraan (0 untuk batal): ").strip().upper()

        if id_kendaraan == "0":
            return False

        penyewaan = self.__penyewaan_service.kembalikan(
            self.__pengguna,
            id_kendaraan
        )

        metode = self._pilih_metode_pembayaran(penyewaan)

        if metode is None:
            bersihkan_layar()
            print("Pembayaran dibatalkan")
            return

        penyewaan = self.__penyewaan_service.bayar(
            self.__pengguna,
            penyewaan,
            metode
        )

        pembayaran = penyewaan.get_pembayaran()

        bersihkan_layar()

        print("========== PEMBAYARAN BERHASIL ==========")
        print(f"ID Penyewaan       : {penyewaan.get_id_penyewaan()}")
        print(f"Total Pembayaran   : {self._rupiah(penyewaan.get_total_pembayaran())}")
        print(f"Metode Pembayaran  : {pembayaran.get_metode_pembayaran()}")
        print(f"Tanggal Pembayaran : {pembayaran.get_tanggal_pembayaran()}")
        print(f"Status Pembayaran  : {pembayaran.get_status_pembayaran()}")
        print(f"Status Penyewaan   : {penyewaan.get_status_penyewaan()}")
        print("=========================================")
        print("Terima kasih telah menggunakan layanan kami!")

    # Memilih metode pembayaran
    def _pilih_metode_pembayaran(self, penyewaan):
        while True:
            bersihkan_layar()

            print("========== RINCIAN TAGIHAN ==========")
            print(f"ID Penyewaan        : {penyewaan.get_id_penyewaan()}")
            print(f"ID Kendaraan        : {penyewaan.get_id_kendaraan()}")
            print(f"Tanggal Sewa        : {penyewaan.get_tanggal_sewa()}")
            print(f"Tanggal Jatuh Tempo : {penyewaan.get_tanggal_jatuh_tempo()}")
            print(f"Tanggal Kembali     : {penyewaan.get_tanggal_pengembalian()}")
            print(f"Biaya Sewa          : {self._rupiah(penyewaan.get_total_biaya_sewa())}")
            print(f"Denda Keterlambatan : {self._rupiah(penyewaan.get_denda_keterlambatan())}")
            print("-------------------------------------")
            print(f"Total Pembayaran    : {self._rupiah(penyewaan.get_total_pembayaran())}")
            print("=====================================")

            print("\n======= METODE PEMBAYARAN =======")

            for nomor, (metode, rekening) in self.METODE_PEMBAYARAN.items():
                print(f"{nomor}. {metode}")

            print("0. Batalkan")
            print("=================================")

            pilihan = input("Pilih metode pembayaran: ").strip()

            if pilihan == "0":
                return None

            if pilihan not in self.METODE_PEMBAYARAN:
                print("Metode pembayaran tidak valid")
                input("\nTekan Enter untuk mencoba kembali...")
                continue

            metode, rekening = self.METODE_PEMBAYARAN[pilihan]

            while True:
                bersihkan_layar()

                print("======= INFORMASI PEMBAYARAN =======")
                print("[SIMULASI PEMBAYARAN]")
                print(f"Bank           : {metode}")
                print(f"Nomor Rekening : {rekening}")
                print(f"Total Bayar    : {self._rupiah(penyewaan.get_total_pembayaran())}")
                print("====================================")

                print("1. Selesai")
                print("2. Ganti Metode Pembayaran")
                print("0. Batalkan")

                konfirmasi = input("Pilih opsi: ").strip()

                if konfirmasi == "1":
                    return metode

                elif konfirmasi == "2":
                    break

                elif konfirmasi == "0":
                    return None

                else:
                    print("Pilihan tidak valid")
                    input("\nTekan Enter untuk mencoba kembali...")

    # Format nominal rupiah
    def _rupiah(self, nominal):
        return "Rp" + f"{nominal:,.0f}".replace(",", ".")
