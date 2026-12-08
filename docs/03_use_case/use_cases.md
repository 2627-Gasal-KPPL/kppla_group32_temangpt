# Use Cases: Tasplit

![Use case diagram](use_case_diagram.png)

## Aturan Umum
- **Input trim:** spasi di awal/akhir input pengguna diabaikan (trim).
- **Case-insensitive deduplicate:** Pengecekan duplikat bersifat case-insensitive, `"Atma"` dan `"atma"` dianggap sama.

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
  - Belum ada anggota: aplikasi menampilkan "Belum ada anggota"
  - Belum ada tugas: aplikasi menampilkan "Belum ada tugas"
  - Belum ada anggota dan tugas: aplikasi menampilkan "Belum ada anggota dan tugas, silakan ditambahkan terlebih dahulu"
- **Rules:**
  - Jika jumlah tugas < jumlah anggota, pembagian tetap dilakukan dengan sebagian anggota tidak mendapat tugas.
  - Jika jumlah tugas > jumlah anggota, pembagian tetap dilakukan dengan sebagian anggota tidak mendapat tugas.
  - Jika dilakukan ulang, pembagian hanya untuk tugas yang belum memiliki pemilik.

## UC4: Lihat Jadwal
- **Actor:** User
- **Requirement:** R4
- **Main steps:**
  1. User memilih fitur `"<lihat jadwal>"`
  2. Aplikasi mengambil nama anggota dan tugas, serta pembagiannya
  3. Aplikasi menampilkan daftar anggota, tugas, dan pembagiannya
- **Wrong input:**
  - Belum ada anggota dan tugas: aplikasi menampilkan "Anggota dan tugas masih kosong."
  - Belum dilakukan pembagian tugas: aplikasi menampilkan "Jadwal masih kosong."

## UC5: Tukar Tugas Antar Anggota
- **Actor:** User
- **Requirement:** R5
- **Main steps:**
  1. User memilih fitur `"<tukar tugas>"`, lalu memasukkan dua anggota dan tugas masing-masing yang akan ditukar
  2. Aplikasi memeriksa bahwa kedua tugas memang dimiliki anggota tersebut
  3. Aplikasi menukar kepemilikan kedua tugas
  4. Aplikasi menampilkan `"Tugas <tugas A> dan <tugas B> berhasil ditukar"`
- **Wrong input:**
  - Anggota tidak ditemukan: aplikasi menampilkan "Anggota tidak ditemukan"
  - Tugas tidak dimiliki anggota tersebut: aplikasi menampilkan `"Tugas <judul> tidak dimiliki oleh <nama>"`
  - Kedua anggota sama: aplikasi menampilkan "Pilih dua anggota terdaftar yang berbeda"

## UC6: Tetapkan Tugas ke Anggota
- **Actor:** User
- **Requirement:** R6
- **Main steps:**
  1. User memilih fitur `"<tetapkan tugas>"`, lalu memasukkan tugas dan anggota tujuan
  2. Aplikasi menemukan tugas dan anggota tersebut
  3. Aplikasi menetapkan tugas ke anggota yang dipilih
  4. Aplikasi menampilkan `"Tugas <judul> ditetapkan ke <nama>"`
- **Wrong input:**
  - Tugas tidak ditemukan: aplikasi menampilkan "Tugas tidak ditemukan"
  - Anggota tidak ditemukan: aplikasi menampilkan "Anggota tidak ditemukan"
- **Rules:**
  - Jika tugas sudah ditetapkan ke anggota, tugas dipindahkan ke anggota baru.
