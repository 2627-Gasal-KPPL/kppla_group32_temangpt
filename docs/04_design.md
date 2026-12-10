# Design: Tasplit

## Commands

| Command | What it Does | Example |
| ------- | ------------ | ------- |
| `add-member <nama>`| Tambah anggota baru | add-member Atma |
| `add-task <judul>` | Tambah tugas baru | add-task Bab 1 |
| `split` | Bagi semua tugas merata ke semua anggota | split |
| `schedule`| Tampilkan jadwal tugas tiap anggota | schedule |
| `swap <anggota1>:<tugas1> ; <anggota2>:<tugas2>` | Tukar tugas antar dua anggota | swap Atma:Bab 1; Nanda:Bab 2 |
| `assign <judul>; <nama>` | Tetapkan tugas ke satu anggota | assign Bab 3; Nanda |
| `exit' | Simpan dan tutup aplikasi | exit |

## Data Storage
Member dan Tasks disimpan di dalam `Tasplit.json`
```json



