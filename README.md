# Dokumentasi Tes Junior Programmer

## Deskripsi
Aplikasi ini adalah hasil pengerjaan tes rekrutmen untuk posisi Junior Programmer. Aplikasi dibangun menggunakan framework **Django** dan database **SQLite**.

## Fitur
1.  **Import Data API**: Script otomatis untuk mengambil data dari API FastPrint dengan autentikasi dinamis (Username/Password digenerate sesuai tanggal server/lokal).
2.  **Manajemen Produk**:
    -   Menampilkan daftar produk.
    -   **Filter Otomatis**: Secara default tampilan utama hanya menampilkan produk dengan status "bisa dijual".
    -   **Show All**: Opsi untuk melihat semua data (termasuk yang tidak bisa dijual).
3.  **CRUD**: Fitur Tambah, Edit, dan Hapus produk.
4.  **Validasi Form**: 
    -   Nama Produk wajib diisi.
    -   Harga harus berupa angka.
5.  **Konfirmasi Hapus**: Menggunakan Javascript `confirm()` alert sebelum menghapus data.

## Struktur Database
Sesuai permintaan soal:
-   **Produk**: `id_produk`, `nama_produk`, `harga`, `kategori_id`, `status_id`
-   **Kategori**: `id_kategori`, `nama_kategori`
-   **Status**: `id_status`, `nama_status`

## Cara Instalasi dan Menjalankan

### 1. Prasyarat
Pastikan Python sudah terinstall di komputer Anda.

### 2. Install Dependencies
Install library yang dibutuhkan (Django dan Requests):
```bash
pip install django requests
```

### 3. Migrasi Database
Siapkan database lokal (SQLite):
```bash
python manage.py migrate
```

### 4. Import Data dari API
Jalankan perintah custom command untuk menarik data dari API:
```bash
python manage.py import_products
```
*Script ini akan melakukan request ke API `recruitment.fastprint.co.id` dengan username dan password yang digenerate secara dinamis (md5) sesuai tanggal hari ini.*

### 5. Jalankan Aplikasi
Jalankan server Django:
```bash
python manage.py runserver
```

### 6. Akses
Buka browser dan kunjungi:
`http://127.0.0.1:8000/`

---
**Teknologi**: Django, HTML, CSS
