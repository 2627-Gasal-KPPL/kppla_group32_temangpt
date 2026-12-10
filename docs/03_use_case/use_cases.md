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
