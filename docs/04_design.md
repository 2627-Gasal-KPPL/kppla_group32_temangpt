# Design: Tasplit

## Commands

| Command             | What it Does                             | Example         |
| ------------------- | ---------------------------------------- | --------------- |
| `add_member <nama>` | Tambah anggota baru                      | add_member Atma |
| `add_task <judul>`  | Tambah tugas baru                        | add_task Bab 1  |
| `split`             | Bagi semua tugas merata ke semua anggota | split           |
| `allocation`        | Tampilkan pembagian tugas tiap anggota   | allocation      |
| `exit`              | Simpan dan tutup aplikasi                | exit            |

## Data Storage

Anggota dan tugas disimpan dalam file `tasplit.json`.

```json
{
  "members": ["Atma", "Nanda"],
  "tasks": ["Bab 1", "Bab 2", "Bab 3: Kesimpulan"]
}
```

## Code Structure

| Function            | Job                                                 | Requirement |
| ------------------- | --------------------------------------------------- | ----------- |
| `add_member()`      | Tambah anggota baru ke daftar                       | R1          |
| `add_task()`        | Tambah tugas baru ke daftar                         | R2          |
| `split_tasks()`     | Bagi semua tugas merata ke semua anggota            | R3          |
| `show_allocation()` | Tampilkan anggota beserta tugasnya                  | R4          |
| `load_data()`       | Baca tasplit.json saat aplikasi mulai               | R5          |
| `save_data()`       | Tulis tasplit.json setelah data berubah             | R5          |
| `main()`            | Baca perintah, panggil function yang sesuai, ulangi | -           |
