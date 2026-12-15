from models.pengguna import Pengguna

class Pelanggan(Pengguna):
    def get_peran(self):
        return "PELANGGAN"
