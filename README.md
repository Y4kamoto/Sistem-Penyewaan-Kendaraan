# Sistem Penyewaan Sepeda Motor

Aplikasi penyewaan sepeda motor berbasis **Command Line Interface (CLI)** yang dikembangkan menggunakan Python dan konsep **Object-Oriented Programming (OOP)**. Aplikasi ini membantu pelanggan menyewa dan mengembalikan kendaraan, serta membantu admin mengelola kendaraan dan melihat riwayat transaksi.

Proyek ini dibuat untuk memenuhi tugas akhir mata kuliah Pemrograman Berbasis Objek oleh Kelompok 4, Informatika R-001.

## Fitur Utama

### Pelanggan
- Registrasi akun dan login.
- Melihat daftar kendaraan yang tersedia.
- Menyewa kendaraan berdasarkan ID dan durasi sewa.
- Mengembalikan kendaraan dan melihat rincian tagihan.
- Menghitung biaya sewa dan denda keterlambatan secara otomatis.
- Melakukan simulasi pembayaran melalui BCA, BRI, atau Mandiri.

### Admin
- Login sebagai admin.
- Melihat seluruh data kendaraan.
- Menambah, memperbarui, dan menghapus data kendaraan sesuai aturan bisnis.
- Melihat riwayat transaksi penyewaan yang telah selesai dan lunas.

## Teknologi

- Python 3
- Command Line Interface (CLI)
- CSV sebagai penyimpanan data permanen
- Object-Oriented Programming (OOP)

## Struktur Proyek

```text
Sistem_Penyewaan_Sepeda_Motor/
├── Main.py
├── models/
│   ├── pengguna.py
│   ├── admin.py
│   ├── pelanggan.py
│   ├── kendaraan.py
│   ├── penyewa.py
│   └── pembayaran.py
├── repositories/
│   ├── csv_repository.py
│   ├── pengguna_repository.py
│   ├── kendaraan_repository.py
│   └── penyewaan_repository.py
├── services/
│   ├── auth_service.py
│   ├── kendaraan_service.py
│   └── penyewaan_service.py
├── menus/
│   ├── menu_admin.py
│   └── menu_pelanggan.py
└── data/
    ├── data_pengguna.csv
    ├── data_kendaraan.csv
    └── data_penyewa.csv
```

| Komponen | Tanggung Jawab |
| --- | --- |
| Main.py | Inisialisasi program, registrasi, login, dan pemilihan menu berdasarkan peran. |
| models | Menyimpan atribut dan perilaku objek pengguna, kendaraan, penyewaan, dan pembayaran. |
| repositories | Membaca, menyimpan, dan memperbarui data CSV. |
| services | Menjalankan validasi dan logika bisnis aplikasi. |
| menus | Menangani input serta menampilkan hasil melalui terminal. |
| data | Menyimpan data pengguna, kendaraan, dan penyewaan. |

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Unduh atau clone repository ini.
3. Buka terminal pada folder utama proyek.
4. Jalankan perintah berikut:

   ```bash
   python Main.py
   ```

   Jika nama file pada repository adalah `main.py`, gunakan `python main.py`. Pada beberapa sistem, perintah Python menggunakan `python3`.

5. Pilih menu registrasi atau login. Registrasi mandiri hanya tersedia untuk pelanggan; akun admin disiapkan melalui data akun admin pada proyek.

Gunakan akun dan data contoh untuk mencoba aplikasi.

## Alur Penyewaan

1. Pelanggan login dan memilih kendaraan tersedia.
2. Pelanggan memasukkan ID kendaraan dan durasi sewa dalam jam.
3. Sistem menghitung biaya sewa, menentukan tanggal jatuh tempo, menyimpan penyewaan berstatus **Berlangsung**, dan mengubah status kendaraan menjadi **Disewa**.
4. Saat pengembalian, sistem memeriksa penyewaan aktif milik pelanggan dan menghitung total tagihan beserta denda jika terlambat.
5. Pelanggan memilih metode pembayaran dan menyelesaikan simulasi pembayaran.
6. Status pembayaran menjadi **Lunas** dan penyewaan menjadi **Selesai**. Kendaraan berkondisi baik kembali berstatus **Tersedia**.
7. Admin dapat melihat transaksi tersebut pada riwayat transaksi.

Biaya sewa = tarif per jam × durasi sewa.

Denda keterlambatan = (tarif per jam ÷ 60) × menit keterlambatan.

Total pembayaran = biaya sewa + denda keterlambatan.

## Penerapan OOP

- **Encapsulation:** atribut objek dikelola melalui getter dan method yang melakukan validasi.
- **Abstraction:** class abstrak Pengguna mendefinisikan method `get_peran()`.
- **Inheritance:** Admin dan Pelanggan mewarisi class Pengguna; repository khusus mewarisi CsvRepository.
- **Polymorphism:** Admin dan Pelanggan memberikan implementasi `get_peran()` yang berbeda untuk menentukan peran pengguna.

Pemisahan model, repository, service, dan menu mengikuti prinsip Single Responsibility (SRP). Program juga menggunakan validasi input dan exception handling untuk menangani proses yang tidak valid.

## Penyimpanan Data

| File | Keterangan |
| --- | --- |
| data_pengguna.csv | Data akun admin dan pelanggan. |
| data_kendaraan.csv | Informasi kendaraan, kondisi, tarif, dan status. |
| data_penyewa.csv | Data penyewaan, biaya, denda, dan pembayaran. |

Riwayat transaksi diperoleh dari data penyewaan yang berstatus Selesai dan pembayarannya Lunas, tanpa membuat file transaksi terpisah.

## Pengujian Fungsional

Berdasarkan hasil pengujian yang dicatat dalam laporan proyek:

| Skenario | Status |
| --- | --- |
| Registrasi dan login pelanggan | Berhasil |
| Penyewaan kendaraan | Berhasil |
| Pengembalian dan pembayaran | Berhasil |
| Melihat riwayat transaksi admin | Berhasil |
| Membuka kembali program dan membaca data tersimpan | Berhasil |

## Anggota Kelompok 4

| Nama | Kontribusi Utama |
| --- | --- |
| M Zaki Daisa Ammar | Model, penerapan OOP, logika bisnis penyewaan dan kendaraan, serta penyimpanan data. |
| Muhammad Sahrul Ihsan | Antarmuka CLI, menu admin dan pelanggan, integrasi program, serta pengelolaan kendaraan. |
| Ihsan Sandi Pratama | Repository CSV, autentikasi, serta pengembangan service dan model. |

## Keterbatasan

- Aplikasi berjalan melalui terminal dan menggunakan penyimpanan CSV lokal.
- Belum mendukung akses bersamaan dari beberapa perangkat.
- Pembayaran hanya berupa simulasi, tanpa integrasi dengan layanan perbankan.
- Belum memiliki pemeriksaan fisik kendaraan saat pengembalian atau perhitungan biaya kerusakan.
- Password disimpan sebagai teks biasa untuk keperluan pembelajaran. Aplikasi ini bukan sistem siap produksi.

**Catatan keamanan:** jangan mengunggah CSV yang berisi akun, password, nomor telepon, alamat, atau data pribadi asli ke repository publik. Gunakan data contoh.
