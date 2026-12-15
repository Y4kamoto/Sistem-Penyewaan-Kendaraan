
from models.pelanggan import Pelanggan

class AuthService:
    def __init__(self, pengguna_repository):
        self.__pengguna_repository = pengguna_repository

    # Membuat ID pelanggan secara otomatis
    def _buat_id_pengguna(self):
        nomor = 1

        while True:
            id_pengguna = f"P{nomor:03d}"

            if self.__pengguna_repository.cari_by_id(id_pengguna) is None:
                return id_pengguna

            nomor += 1

    # Registrasi pelanggan
    def register(self, data_pengguna):
        nama_lengkap = data_pengguna["nama_lengkap"].strip()
        username = data_pengguna["username"].strip()
        password = data_pengguna["password"]
        no_telepon = data_pengguna["no_telepon"].strip()
        alamat = data_pengguna["alamat"].strip()

        # Validasi data registrasi
        if not all([nama_lengkap, username, password.strip(), no_telepon, alamat]):
            raise ValueError("Seluruh data pengguna wajib diisi")

        if len(username) < 3:
            raise ValueError("Username minimal 3 karakter")

        if len(password) < 6:
            raise ValueError("Password minimal 6 karakter")

        if not no_telepon.isascii() or not no_telepon.isdigit():
            raise ValueError("Nomor telepon harus berupa angka")

        if not 10 <= len(no_telepon) <= 13:
            raise ValueError("Nomor telepon harus terdiri dari 10-13 digit")

        if not no_telepon.startswith("08"):
            raise ValueError("Nomor telepon harus diawali dengan 08")

        if self.__pengguna_repository.cari_by_username(username) is not None:
            raise ValueError("Username sudah digunakan")

        id_pengguna = self._buat_id_pengguna()

        pelanggan = Pelanggan(
            id_pengguna,
            nama_lengkap,
            username,
            password,
            no_telepon,
            alamat
        )

        self.__pengguna_repository.simpan(pelanggan, password)

        return pelanggan

    # Login pengguna
    def login(self, username, password):
        if not username.strip() or not password:
            raise ValueError("Username dan password wajib diisi")

        pengguna = self.__pengguna_repository.cari_by_username(username.strip())

        if pengguna is None or not pengguna.cocok_password(password):
            raise ValueError("Username atau password salah")

        return pengguna
