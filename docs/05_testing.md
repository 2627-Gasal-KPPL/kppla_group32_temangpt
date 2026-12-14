# Testing: Tasplit

## Test Cases (Run 1)

| ID  | Req | Input                                                                                   | Expected                                                            | Actual                                                              | Result |
| --- | --- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------ |
| T1  | R1  | `add_member Atma`                                                                       | `Anggota Atma ditambahkan`                                          | `Anggota Atma ditambahkan`                                          | Pass   |
| T2  | R1  | `add_member   Atma  ` (spasi berlebih)                                                  | `Anggota Atma ditambahkan`                                          | `Anggota Atma ditambahkan`                                          | Pass   |
| T3  | R1  | `add_member ` (kosong / spasi)                                                          | `Nama anggota tidak boleh kosong`                                   | `Nama anggota tidak boleh kosong`                                   | Pass   |
| T4  | R1  | `add_member atma` (duplikat case-insensitive)                                           | `Anggota sudah ada`                                                 | `Anggota sudah ada`                                                 | Pass   |
| T5  | R1  | `add_member Atma` saat `save_data()` gagal (`OSError`)                                  | `Gagal menyimpan data anggota` dan data in-memory di-rollback       | `Gagal menyimpan data anggota` dan data in-memory di-rollback       | Pass   |
| T6  | R2  | `add_task Bab 1`                                                                        | `Tugas Bab 1 ditambahkan`                                           | `Tugas Bab 1 ditambahkan`                                           | Pass   |
| T7  | R2  | `add_task ` (kosong / spasi)                                                            | `Judul tugas tidak boleh kosong`                                    | `Judul tugas tidak boleh kosong`                                    | Pass   |
| T8  | R2  | `add_task bab 1` (duplikat case-insensitive)                                            | `Tugas sudah ada`                                                   | `Tugas sudah ada`                                                   | Pass   |
| T9  | R2  | `add_task Bab 1` saat `save_data()` gagal (`OSError`)                                   | `Gagal menyimpan data tugas` dan data in-memory di-rollback         | `Gagal menyimpan data tugas` dan data in-memory di-rollback         | Pass   |
| T10 | R3  | `split` (anggota dan tugas kosong)                                                      | `Belum ada anggota dan tugas, silakan ditambahkan terlebih dahulu`  | `Belum ada anggota dan tugas, silakan ditambahkan terlebih dahulu`  | Pass   |
| T11 | R3  | `split` (anggota ada, tugas kosong)                                                     | `Belum ada tugas`                                                   | `Belum ada tugas`                                                   | Pass   |
| T12 | R3  | `split` (tugas ada, anggota kosong)                                                     | `Belum ada anggota`                                                 | `Belum ada anggota`                                                 | Pass   |
| T13 | R3  | `split` (2 anggota, 2 tugas / 4 anggota, 2 tugas / 3 anggota, 100 tugas)                | `Tugas berhasil dibagi ke <jumlah> anggota`, selisih beban `<= 1`   | `Tugas berhasil dibagi ke <jumlah> anggota`, selisih beban `<= 1`   | Pass   |
| T14 | R3  | `split` ulang setelah menambah tugas baru                                               | Pemilik tugas lama tetap, hanya tugas baru yang dibagi merata       | Pemilik tugas lama tetap, hanya tugas baru yang dibagi merata       | Pass   |
| T15 | R4  | `allocation` (anggota dan tugas kosong)                                                 | `Anggota dan tugas masih kosong.`                                   | `Anggota dan tugas masih kosong.`                                   | Pass   |
| T16 | R4  | `allocation` sebelum `split`                                                            | `Jadwal masih kosong.`                                              | `Jadwal masih kosong.`                                              | Pass   |
| T17 | R4  | `allocation` setelah `split`                                                            | Menampilkan `<tugas>: <anggota>` untuk seluruh tugas                | Menampilkan `<tugas>: <anggota>` untuk seluruh tugas                | Pass   |
| T18 | R5  | Jalankan sesi 1 (`add_member`, `add_task`, `exit`), lalu sesi 2 (`split`, `allocation`) | Data tersimpan di `tasplit.json` dan termuat kembali di sesi 2      | Data tersimpan di `tasplit.json` dan termuat kembali di sesi 2      | Pass   |
| T19 | R5  | `tasplit.json` tidak ada saat aplikasi mulai                                            | Inisialisasi `members` dan `tasks` kosong tanpa crash               | Inisialisasi `members` dan `tasks` kosong tanpa crash               | Pass   |
| T20 | R5  | `tasplit.json` corrupt / format salah / item duplikat                                   | Menampilkan `Gagal membaca data: ...` dan keluar bersih tanpa crash | Menampilkan `Gagal membaca data: ...` dan keluar bersih tanpa crash | Fail   |

## Run 2 (After fixing T20)

| ID  | Req | Input                                                 | Expected                                                            | Actual                                                              | Result |
| --- | --- | ----------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------ |
| T20 | R5  | `tasplit.json` corrupt / format salah / item duplikat | Menampilkan `Gagal membaca data: ...` dan keluar bersih tanpa crash | Menampilkan `Gagal membaca data: ...` dan keluar bersih tanpa crash | Pass   |

## Run 3 (After merging `main` & fixing `do_allocation`)

Ringkasan eksekusi `pytest` (`PYTHONPATH=src pytest`): **57 passed in 0.21s** (`tests/test_cli.py`, `tests/test_core.py`, `tests/test_storage.py`).

| ID  | Req | Input                                                                                   | Expected                                                                                               | Actual                                                                                                 | Result |
| --- | --- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | ------ |
| T16 | R4  | `allocation` sebelum `split`                                                            | Menampilkan `Anggota: ...`, `Tugas masih kosong.`, dan `Anggota belum mendapat tugas: ...` tanpa error | Menampilkan `Anggota: Atma`, `Tugas masih kosong.`, dan `Anggota belum mendapat tugas: Atma`           | Pass   |
| T17 | R4  | `allocation` setelah `split`                                                            | Menampilkan `Anggota: ...`, `Tugas: ...`, `Pembagian Tugas`, dan `<tugas> -> <anggota>`                | Menampilkan `Anggota: Atma`, `Tugas: Bab 1`, `Pembagian Tugas`, dan `Bab 1 -> Atma`                    | Pass   |
| T18 | R5  | Jalankan sesi 1 (`add_member`, `add_task`, `exit`), lalu sesi 2 (`split`, `allocation`) | Data tersimpan di `tasplit.json`, termuat di sesi 2, dan menampilkan `<tugas> -> <anggota>`            | Data tersimpan di `tasplit.json`, termuat di sesi 2, dan menampilkan `Bab 1 -> Atma`, `Bab 2 -> Nanda` | Pass   |
