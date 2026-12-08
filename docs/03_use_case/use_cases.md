# Use Cases: Tasplit

<img width="399" height="475" alt="Cuplikan layar 2026-12-08 211030" src="https://github.com/user-attachments/assets/53cce17a-4f78-45e8-bf8f-b003fec85376" />


## UC1: Tambah Anggota
- **Actor:** User
- **Requirement:** R1
- **Main steps:**
  1. User memilih fitur `"<tambah anggota>"` dan memasukkan nama anggota
  2. Aplikasi menyimpan anggota baru
  3. Aplikasi menampilkan `"Anggota <nama> ditambahkan"`
- **Wrong input:**
  - Nama kosong: aplikasi menampilkan "Nama anggota tidak boleh kosong"
  - Nama sudah terdaftar: aplikasi menampilkan "Anggota sudah ada"

## UC2: Tambah Tugas
- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. User memilih fitur `"<tambah tugas>"` dan memasukkan judul tugas
  2. Aplikasi menyimpan tugas baru
  3. Aplikasi menampilkan `"Tugas <judul> ditambahkan"`
- **Wrong input:**
  - Judul kosong: aplikasi menampilkan "Judul tugas tidak boleh kosong"
  - Judul sudah terdaftar: aplikasi menampilkan "Tugas sudah ada"

## UC3: Bagi Tugas Merata
- **Actor:** User
- **Requirement:** R3
- **Main steps:**
  1. User memilih fitur `"<bagi tugas secara merata>"`
  2. Aplikasi membagi semua tugas ke semua anggota dengan jumlah yang seimbang
  3. Aplikasi menampilkan `"Tugas berhasil dibagi ke <jumlah> anggota"`
- **Wrong input:**
  - Belum ada anggota: aplikasi menampilkan  "Belum ada anggota"
  - Belum ada tugas: aplikasi menampilkan "Belum ada tugas"
  - Belum ada anggota dan tugas: aplikasi menampilkan "Belum ada anggota dan tugas silahkan ditambahkan terlebih dahulu"

## UC4: Lihat Jadwal
- **Actor:** User
- **Requirement:** R4
- **Main steps:**
  1. User memilih fitur `"<lihat jadwal>"`
  2. Aplikasi mengambil pembagian tugas setiap anggota
  3. Aplikasi menampilkan daftar anggota beserta tugas masing-masing
- **Wrong input:**
  - Belum ada pembagian tugas: aplikasi menampilkan "Jadwal masih kosong"

## UC5: Tukar Tugas Antar Anggota
- **Actor:** User
- **Requirement:** R5
- **Main steps:**
  1. User memilih fitur <tukar tugas>, lalu memasukkan dua anggota dan tugas masing-masing yang akan ditukar
  2. Aplikasi memeriksa bahwa kedua tugas memang dimiliki anggota tersebut
  3. Aplikasi menukar kepemilikan kedua tugas
  4. Aplikasi menampilkan `"Tugas <tugas A> dan <tugas B> berhasil ditukar"`
- **Wrong input:**
  - Anggota tidak ditemukan: aplikasi menampilkan "Anggota tidak ditemukan"
  - Tugas tidak dimiliki anggota tersebut: aplikasi menampilkan `"Tugas tidak ditemukan pada <nama> tersebut"`
  - Kedua anggota sama: aplikasi menampilkan "Pilih dua anggota terdaftar yang berbeda"

## UC6: Tetapkan Tugas ke Anggota
- **Actor:** User
- **Requirement:** R6
- **Main steps:**
  1. User memilih fitur <tetapkan tugas>, lalu memasukkan tugas dan anggota tujuan
  2. Aplikasi menemukan tugas dan anggota tersebut
  3. Aplikasi menetapkan tugas ke anggota yang dipilih
  4. Aplikasi menampilkan `"Tugas <judul> ditetapkan ke <nama>"`
- **Wrong input:**
  - Tugas tidak ditemukan: app menampilkan "Tugas tidak ditemukan"
  - Anggota tidak ditemukan: app menampilkan "Anggota tidak ditemukan"
