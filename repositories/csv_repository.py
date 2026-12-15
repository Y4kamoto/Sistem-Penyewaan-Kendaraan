import csv
from pathlib import Path


class CsvRepository:
    def __init__(self, nama_file, header):
        self._nama_file = Path(__file__).resolve().parent.parent / "data" / nama_file
        self._header = header

        self._nama_file.parent.mkdir(parents=True, exist_ok=True)

    # Membaca seluruh data CSV
    def _baca_semua(self):
        try:
            with open(self._nama_file, mode="r", newline="", encoding="utf-8-sig") as file:
                reader = csv.DictReader(file)
                return list(reader)

        except FileNotFoundError:
            return []

        except OSError as e:
            raise OSError(f"Gagal membaca data CSV: {e}")

    # Menyimpan seluruh data CSV
    def _tulis_semua(self, daftar):
        file_sementara = self._nama_file.with_suffix(".tmp")

        try:
            with open(file_sementara, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=self._header)

                writer.writeheader()
                writer.writerows(daftar)

            file_sementara.replace(self._nama_file)

        except OSError as e:
            raise OSError(f"Gagal menyimpan data CSV: {e}")

    # Mencari data berdasarkan ID
    def cari_by_id(self, id):
        daftar = self._baca_semua()

        for baris in daftar:
            if baris.get(self._header[0]) == str(id):
                return baris

        return None
