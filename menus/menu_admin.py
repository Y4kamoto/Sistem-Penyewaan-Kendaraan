
import os

def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")

class MenuAdmin:
    def __init__(self, pengguna, kendaraan_service, penyewaan_service):
        if pengguna.get_peran() != "ADMIN":
            raise ValueError("Menu ini hanya dapat diakses oleh admin")

        self.__pengguna = pengguna
        self.__kendaraan_service = kendaraan_service
        self.__penyewaan_service = penyewaan_service

    # Menu utama admin
    def jalankan(self):
        while True:
            bersihkan_layar()

            print("========== MENU ADMIN ==========")
            print(f"Selamat datang, {self.__pengguna.get_nama_lengkap()}")
            print("1. Kelola Kendaraan")
            print("2. Lihat Riwayat Transaksi")
            print("0. Logout")
            print("================================")

            pilihan = input("Pilih menu: ").strip()

            bersihkan_layar()

            try:
                if pilihan == "1":
                    self._kelola_kendaraan()
                    continue

                elif pilihan == "2":
                    self._lihat_riwayat_transaksi()

                elif pilihan == "0":
                    print("Berhasil logout")
                    break

                else:
                    print("Pilihan tidak valid")

            except (ValueError, TypeError, OSError) as e:
                print(f"Error: {e}")

            input("\nTekan Enter untuk kembali ke menu...")

    # Menu pengelolaan kendaraan
    def _kelola_kendaraan(self):
        while True:
            bersihkan_layar()

            print("======= KELOLA KENDARAAN =======")
            print("1. Lihat Semua Kendaraan")
            print("2. Tambah Kendaraan")
            print("3. Perbarui Kendaraan")
            print("4. Hapus Kendaraan")
            print("0. Kembali")
            print("================================")

            pilihan = input("Pilih menu: ").strip()

            bersihkan_layar()

            try:
                if pilihan == "1":
                    self._lihat_kendaraan()

                elif pilihan == "2":
                    self._tambah_kendaraan()

                elif pilihan == "3":
                    self._perbarui_kendaraan()

                elif pilihan == "4":
                    self._hapus_kendaraan()

                elif pilihan == "0":
                    break

                else:
                    print("Pilihan tidak valid")

            except (ValueError, TypeError, OSError) as e:
                print(f"Error: {e}")

            input("\nTekan Enter untuk kembali ke menu...")

    # Menampilkan seluruh kendaraan
    def _lihat_kendaraan(self):
        daftar = self.__kendaraan_service.daftar_semua()

        if not daftar:
            print("Belum ada data kendaraan")
            return daftar

        print("========== DAFTAR KENDARAAN ==========")

        for kendaraan in daftar:
            print(f"ID          : {kendaraan.get_id_kendaraan()}")
            print(f"Jenis       : {kendaraan.get_jenis_kendaraan()}")
            print(f"Merek       : {kendaraan.get_merek()}")
            print(f"Nama        : {kendaraan.get_nama_kendaraan()}")
            print(f"Tahun       : {kendaraan.get_tahun()}")
            print(f"Kondisi     : {kendaraan.get_kondisi()}")
            print(f"Tarif/Jam   : {self._rupiah(kendaraan.get_tarif_per_jam())}")
            print(f"Status      : {kendaraan.get_status_kendaraan()}")
            print("--------------------------------------")

        return daftar

    # Menambahkan kendaraan baru
    def _tambah_kendaraan(self):
        print("======= TAMBAH KENDARAAN =======")

        data_kendaraan = {
            "id_kendaraan": input("ID kendaraan: "),
            "jenis_kendaraan": input("Jenis kendaraan: "),
            "merek": input("Merek kendaraan: "),
            "nama_kendaraan": input("Nama kendaraan: "),
            "tahun": input("Tahun kendaraan: "),
            "tarif_per_jam": input("Tarif per jam: "),
            "kondisi": input("Kondisi (Baik/Rusak/Perawatan): ").strip().title()
        }

        kendaraan = self.__kendaraan_service.tambah_data_kendaraan(data_kendaraan)

        print(f"\nKendaraan {kendaraan.get_id_kendaraan()} berhasil ditambahkan")

    # Memperbarui informasi kendaraan
    def _perbarui_kendaraan(self):
        daftar = self._lihat_kendaraan()

        if not daftar:
            return

        print("\n======= PERBARUI KENDARAAN =======")

        id_kendaraan = input("Masukkan ID kendaraan (0 untuk batal): ").strip().upper()

        if id_kendaraan == "0":
            return

        bersihkan_layar()

        print("======= PERBARUI KENDARAAN =======")
        print(f"ID kendaraan: {id_kendaraan}")
        print("Kosongkan input jika data tidak ingin diubah.\n")

        data = {}

        kolom = {
            "jenis_kendaraan": "Jenis kendaraan",
            "merek": "Merek kendaraan",
            "nama_kendaraan": "Nama kendaraan",
            "tahun": "Tahun kendaraan",
            "tarif_per_jam": "Tarif per jam",
            "kondisi": "Kondisi (Baik/Rusak/Perawatan)"
        }

        for key, label in kolom.items():
            nilai = input(f"{label}: ").strip()

            if nilai:
                if key == "kondisi":
                    nilai = nilai.title()

                data[key] = nilai

        if not data:
            print("Tidak ada perubahan data")
            return

        self.__kendaraan_service.perbarui_data_kendaraan(id_kendaraan, data)

        print("\nData kendaraan berhasil diperbarui")

    # Menghapus kendaraan
    def _hapus_kendaraan(self):
        daftar = self._lihat_kendaraan()

        if not daftar:
            return

        print("\n======= HAPUS KENDARAAN =======")

        id_kendaraan = input("Masukkan ID kendaraan (0 untuk batal): ").strip().upper()

        if id_kendaraan == "0":
            return

        bersihkan_layar()

        print("======= HAPUS KENDARAAN =======")

        konfirmasi = input(f"Hapus kendaraan {id_kendaraan}? (y/n): ").strip().lower()

        if konfirmasi != "y":
            print("Penghapusan dibatalkan")
            return

        self.__kendaraan_service.hapus(id_kendaraan)

        print("\nKendaraan berhasil dihapus")

    # Menampilkan riwayat transaksi
    def _lihat_riwayat_transaksi(self):
        daftar = self.__penyewaan_service.lihat_riwayat_transaksi(self.__pengguna)

        if not daftar:
            print("Belum ada transaksi yang selesai")
            return

        print("========== RIWAYAT TRANSAKSI ==========")

        for penyewaan in daftar:
            pembayaran = penyewaan.get_pembayaran()

            print(f"ID Penyewaan        : {penyewaan.get_id_penyewaan()}")
            print(f"ID Pengguna         : {penyewaan.get_id_pengguna()}")
            print(f"ID Kendaraan        : {penyewaan.get_id_kendaraan()}")
            print(f"Tanggal Sewa        : {penyewaan.get_tanggal_sewa()}")
            print(f"Tanggal Jatuh Tempo : {penyewaan.get_tanggal_jatuh_tempo()}")
            print(f"Tanggal Kembali     : {penyewaan.get_tanggal_pengembalian()}")
            print(f"Durasi Sewa         : {penyewaan.get_durasi_sewa()} jam")
            print(f"Biaya Sewa          : {self._rupiah(penyewaan.get_total_biaya_sewa())}")
            print(f"Denda Keterlambatan : {self._rupiah(penyewaan.get_denda_keterlambatan())}")
            print(f"Total Pembayaran    : {self._rupiah(penyewaan.get_total_pembayaran())}")
            print(f"Metode Pembayaran   : {pembayaran.get_metode_pembayaran()}")
            print(f"Tanggal Pembayaran  : {pembayaran.get_tanggal_pembayaran()}")
            print(f"Status Pembayaran   : {pembayaran.get_status_pembayaran()}")
            print(f"Status Penyewaan    : {penyewaan.get_status_penyewaan()}")
            print("--------------------------------------")

    # Format nominal rupiah
    def _rupiah(self, nominal):
        return "Rp" + f"{nominal:,.0f}".replace(",", ".")
