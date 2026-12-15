import os

from repositories.pengguna_repository import PenggunaRepository
from repositories.kendaraan_repository import KendaraanRepository
from repositories.penyewaan_repository import PenyewaanRepository

from services.auth_service import AuthService
from services.kendaraan_service import KendaraanService
from services.penyewaan_service import PenyewaanService

from menus.menu_admin import MenuAdmin
from menus.menu_pelanggan import MenuPelanggan

def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")

def main():
    # Inisialisasi Repository
    pengguna_repository = PenggunaRepository()
    kendaraan_repository = KendaraanRepository()
    penyewaan_repository = PenyewaanRepository()

    # Inisialisasi Service
    auth_service = AuthService(pengguna_repository)

    kendaraan_service = KendaraanService(
        kendaraan_repository,
        penyewaan_repository
    )

    penyewaan_service = PenyewaanService(
        penyewaan_repository,
        kendaraan_repository
    )

    # Menu utama
    while True:
        bersihkan_layar()

        print("========================================")
        print("    SISTEM PENYEWAAN SEPEDA MOTOR")
        print("========================================")
        print("1. Login")
        print("2. Registrasi")
        print("0. Keluar")
        print("========================================")

        pilihan = input("Pilih menu: ").strip()

        bersihkan_layar()

        try:
            if pilihan == "1":
                print("========== LOGIN ==========")

                username = input("Username: ").strip()
                password = input("Password: ")

                pengguna = auth_service.login(username, password)

                # Menentukan menu berdasarkan role pengguna
                if pengguna.get_peran() == "ADMIN":
                    menu = MenuAdmin(
                        pengguna,
                        kendaraan_service,
                        penyewaan_service
                    )

                    menu.jalankan()

                elif pengguna.get_peran() == "PELANGGAN":
                    menu = MenuPelanggan(
                        pengguna,
                        kendaraan_service,
                        penyewaan_service
                    )

                    menu.jalankan()

                else:
                    raise ValueError("Peran pengguna tidak dikenal")

                continue

            elif pilihan == "2":
                print("======= REGISTRASI PELANGGAN =======")
                nama_lengkap = input("Nama lengkap: ").strip()

                # Validasi username
                while True:
                    username = input("Username (minimal 3 karakter): ").strip()
                    if len(username) < 3:
                        print("Error: Username minimal 3 karakter")
                    else:
                        break

                # Validasi password
                while True:
                    password = input("Password (minimal 6 karakter): ")
                    if len(password) < 6:
                        print("Error: Password minimal 6 karakter")
                    else:
                        break

                # Validasi konfirmasi password
                while True:
                    konfirmasi_password = input("Konfirmasi password: ")
                    if password != konfirmasi_password:
                        print("Error: Konfirmasi password tidak cocok")
                    else:
                        break

                # Validasi nomor telepon
                while True:
                    no_telepon = input("Nomor telepon (10-13 digit): ").strip()

                    if not no_telepon.isascii() or not no_telepon.isdigit():
                        print("Error: Nomor telepon hanya boleh berisi angka")

                    elif not 10 <= len(no_telepon) <= 13:
                        print("Error: Nomor telepon harus terdiri dari 10-13 digit")

                    elif not no_telepon.startswith("08"):
                        print("Error: Nomor telepon harus diawali dengan 08")

                    else:
                        break

                while True:
                    alamat = input("Alamat: ").strip()
                    if not alamat:
                        print("Error: Alamat tidak boleh kosong")
                    else:
                        break

                data_pengguna = {
                    "nama_lengkap": nama_lengkap,
                    "username": username,
                    "password": password,
                    "no_telepon": no_telepon,
                    "alamat": alamat
                }

                pelanggan = auth_service.register(data_pengguna)

                bersihkan_layar()

                print("========== REGISTRASI BERHASIL ==========")
                print(f"ID Pengguna : {pelanggan.get_id_pengguna()}")
                print(f"Nama        : {pelanggan.get_nama_lengkap()}")
                print(f"Username    : {pelanggan.get_username()}")
                print("=========================================")
                print("Silakan login menggunakan akun Anda.")

            elif pilihan == "0":
                print("Terima kasih telah menggunakan program kami!")
                break

            else:
                print("Pilihan tidak valid")

        except (ValueError, TypeError, OSError) as e:
            print(f"\nError: {e}")

        input("\nTekan Enter untuk kembali ke menu...")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")