# Design: Tasplit

## Commands

| Command                                          | What it Does                             | Example                      |
| ------------------------------------------------ | ---------------------------------------- | ---------------------------- |
| `add-member <nama>`                              | Tambah anggota baru                      | add-member Atma              |
| `add-task <judul>`                               | Tambah tugas baru                        | add-task Bab 1               |
| `split`                                          | Bagi semua tugas merata ke semua anggota | split                        |
| `schedule`                                       | Tampilkan jadwal tugas tiap anggota      | schedule                     |
| `swap <anggota1>:<tugas1> ; <anggota2>:<tugas2>` | Tukar tugas antar dua anggota            | swap Atma:Bab 1; Nanda:Bab 2 |
| `assign <judul>; <nama>`                         | Tetapkan tugas ke satu anggota           | assign Bab 3; Nanda          |
| `exit`                                           | Simpan dan tutup aplikasi                | exit                         |

## Data Storage

Member dan Tasks disimpan di dalam `tasplit.json`

```json
{
  "members": ["Atma", "Nanda"],
  "tasks": ["Bab 1", "Bab 2"],
  "schedule": null
}
```

## Code Structure

| Function          | Job                                                 | Requirement |
| ----------------- | --------------------------------------------------- | ----------- |
| `add_member()`    | Tambah anggota baru ke daftar                       | R1          |
| `add_task()`      | Tambah tugas baru ke daftar                         | R2          |
| `split_tasks()`   | Bagi semua tugas merata ke semua anggota            | R3          |
| `show_schedule()` | Tampilkan anggota beserta tugasnya                  | R4          |
| `swap_tasks()`    | Tukar kepemilikan dua tugas antar dua anggota       | R5          |
| `assign_task()`   | Tetapkan satu tugas ke satu anggota                 | R6          |
| `load_data()`     | Baca tasplit.json saat aplikasi mulai               | -           |
| `save_data()`     | Tulis tasplit.json setelah data berubah             | -           |
| `main()`          | Baca perintah, panggil function yang sesuai, ulangi | -           |
