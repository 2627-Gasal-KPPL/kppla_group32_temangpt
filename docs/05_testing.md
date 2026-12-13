# Testing: Tasplit

## Test Cases (Run 1)
|ID|Req|Input|Expected|Actual|Result|
|--|---|-----|--------|------|------|
|T1| R1| add_member atma|Anggota atma ditambahkan|Anggota atma ditambahkan|Pass|
|T2| R1| add_member nanda|Anggota nanda ditambahkan|Anggota nanda ditambahkan|Pass|
|T3| R2| add_task membuat CLI|Tugas membuat CLI ditambahkan|Tugas membuat CLI ditambahkan|Pass|
|T4| R2| add_task membuat Allocator| Tugas membuat Allocator ditambahkan| Tugas membuat Allocator ditambahkan|Pass|
|T5| R2| add_task membuat Dokumentasi| Tugas membuat Dokumentasi ditambahkan| Tugas membuat Dokumentasi ditambahkan|Pass|
|T6| R3| split | Tugas berhasil dibagi ke 2 anggota |  Tugas berhasil dibagi ke 2 anggota |Pass|
|T7| R4| Allocation | membuat CLI: atma        |
                      membuat Allocator:nanda
                    |  membuat Dokumentasi:atma|
