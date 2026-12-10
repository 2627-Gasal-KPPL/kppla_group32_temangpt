# Design: Tasplit

## Commands

| Command             | What it Does                             | Example         |
| ------------------- | ---------------------------------------- | --------------- |
| `add-member <nama>` | Tambah anggota baru                      | add-member Atma |
| `add-task <judul>`  | Tambah tugas baru                        | add-task Bab 1  |
| `split`             | Bagi semua tugas merata ke semua anggota | split           |
| `schedule`          | Tampilkan jadwal tugas tiap anggota      | schedule        |
| `exit`              | Simpan dan tutup aplikasi                | exit            |

## Data Storage

Anggota, tugas, dan pembagiannya disimpan di dalam `tasplit.json`.

### Aplikasi Baru Dimulai

```json
{
  "members": [],
  "tasks": [],
  "task-allocation": {}
}
```

### Anggota dan Tugas telah Ditambahkan

```json
{
  "members": ["Atma", "Nanda"],
  "tasks": ["Bab 1", "Bab 2", "Bab 3: Kesimpulan"],
  "task-allocation": {
    "Bab 1": null,
    "Bab 2": null,
    "Bab 3: Kesimpulan": null
  }
}
```

### Tugas telah Dibagikan

```json
{
  "members": ["Atma", "Nanda"],
  "tasks": ["Bab 1", "Bab 2", "Bab 3: Kesimpulan"],
  "task-allocation": {
    "Bab 1": "Atma",
    "Bab 2": "Nanda",
    "Bab 3: Kesimpulan": null
  }
}
```

## Code Structure

| Function          | Job                                                 | Requirement |
| ----------------- | --------------------------------------------------- | ----------- |
| `add_member()`    | Tambah anggota baru ke daftar                       | R1          |
| `add_task()`      | Tambah tugas baru ke daftar                         | R2          |
| `split_tasks()`   | Bagi semua tugas merata ke semua anggota            | R3          |
| `show_schedule()` | Tampilkan anggota beserta tugasnya                  | R4          |
| `load_data()`     | Baca tasplit.json saat aplikasi mulai               | -           |
| `save_data()`     | Tulis tasplit.json setelah data berubah             | -           |
| `main()`          | Baca perintah, panggil function yang sesuai, ulangi | -           |
