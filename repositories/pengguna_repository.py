from models.admin import Admin
from models.pelanggan import Pelanggan
from repositories.csv_repository import CsvRepository


class PenggunaRepository(CsvRepository):
    HEADER = [
        "id_pengguna", "nama_lengkap", "username",
        "password", "no_telepon", "alamat", "role"
    ]

    # Menentukan class berdasarkan role
    KELAS_PERAN = {
        "ADMIN": Admin,
        "PELANGGAN": Pelanggan
    }

    def __init__(self, nama_file="data_pengguna.csv"):
        super().__init__(nama_file, self.HEADER)

    # Konversi dictionary menjadi objek Admin atau Pelanggan
    def _ke_objek(self, baris):
        kelas = self.KELAS_PERAN.get(baris["role"])

        if kelas is None:
            raise ValueError(f"Role tidak dikenal: {baris['role']}")

        return kelas(
            baris["id_pengguna"],
            baris["nama_lengkap"],
            baris["username"],
            baris["password"],
            baris["no_telepon"],
            baris["alamat"]
        )

    # Konversi objek menjadi dictionary
    def _ke_baris(self, pengguna, password):
        return {
            "id_pengguna"  : pengguna.get_id_pengguna(),
            "nama_lengkap" : pengguna.get_nama_lengkap(),
            "username"     : pengguna.get_username(),
            "password"     : password,
            "no_telepon"   : pengguna.get_no_telepon(),
            "alamat"       : pengguna.get_alamat(),
            "role"         : pengguna.get_peran()
        }

    # Membandingkan username tanpa membedakan huruf besar dan kecil
    def _username_sama(self, pertama, kedua):
        return pertama.strip().lower() == kedua.strip().lower()

    # Memastikan password sesuai dengan objek pengguna
    def _cek_password(self, pengguna, password):
        if not password:
            raise ValueError("Password tidak boleh kosong")

        if not pengguna.cocok_password(password):
            raise ValueError("Password tidak sesuai dengan objek pengguna")

    # Mengambil semua pengguna
    def semua(self):
        return [self._ke_objek(baris) for baris in self._baca_semua()]

    # Mencari pengguna berdasarkan ID
    def cari_by_id(self, id_pengguna):
        baris = super().cari_by_id(id_pengguna)

        if baris is None:
            return None

        return self._ke_objek(baris)

    # Mencari pengguna berdasarkan username
    def cari_by_username(self, username):
        for baris in self._baca_semua():
            if self._username_sama(baris["username"], username):
                return self._ke_objek(baris)

        return None

    # Menambahkan atau memperbarui data pengguna
    def simpan(self, pengguna, password=None):
        daftar = self._baca_semua()
        id_pengguna = pengguna.get_id_pengguna()

        # Memastikan username tidak digunakan pengguna lain
        for baris in daftar:
            if baris["id_pengguna"] != id_pengguna and self._username_sama(baris["username"], pengguna.get_username()):
                raise ValueError("Username sudah digunakan")

        # Memperbarui pengguna yang sudah ada
        for indeks, baris in enumerate(daftar):
            if baris["id_pengguna"] == id_pengguna:
                if password is None:
                    password = baris["password"]

                self._cek_password(pengguna, password)

                daftar[indeks] = self._ke_baris(pengguna, password)
                self._tulis_semua(daftar)
                return

        # Menambahkan pengguna baru
        self._cek_password(pengguna, password)

        daftar.append(self._ke_baris(pengguna, password))
        self._tulis_semua(daftar)
