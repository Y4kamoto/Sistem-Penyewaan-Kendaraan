from abc import ABC, abstractmethod

class Pengguna(ABC):        # Parent 
    def __init__(self, id_pengguna,nama_lengkap,username,password,no_telepon,alamat):
        self.__id_pengguna  = id_pengguna
        self.__nama_lengkap = nama_lengkap
        self.__username     = username
        self.__password     = password
        self.__no_telepon   = no_telepon
        self.__alamat       = alamat

    # Getter methods
    def get_id_pengguna(self):
        return self.__id_pengguna

    def get_nama_lengkap(self):
        return self.__nama_lengkap

    def get_username(self):
        return self.__username

    def get_no_telepon(self):
        return self.__no_telepon

    def get_alamat(self):
        return self.__alamat

    def cocok_password(self, input_password):
        return self.__password == input_password            

    @abstractmethod
    def get_peran(self):
        pass
