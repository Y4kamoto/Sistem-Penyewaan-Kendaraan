from models.pengguna import Pengguna

class Admin(Pengguna):
    def get_peran(self):
        return "ADMIN"
