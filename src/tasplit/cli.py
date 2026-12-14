import cmd

from tasplit.core import TaskAllocator


class CLI(cmd.Cmd):
    prompt = "tasplit> "

    def __init__(self, task_allocator: TaskAllocator):
        super().__init__()

        self.__task_allocator = task_allocator

    def do_add_member(self, arg: str) -> None:
        """Tambah anggota: add_member <nama anggota>"""

        name = arg.strip()

        if not name:
            print("Nama anggota tidak boleh kosong")
            return

        try:
            self.__task_allocator.add_member(name)
            print(f"Anggota {name} ditambahkan")

        except ValueError as error:
            print(error)

        except OSError:
            print("Gagal menyimpan data anggota")

    def do_add_task(self, arg: str) -> None:
        """Tambah tugas: add_task <judul tugas>"""

        task = arg.strip()

        if not task:
            print("Judul tugas tidak boleh kosong")
            return

        try:
            self.__task_allocator.add_task(task)
            print(f"Tugas {task} ditambahkan")

        except ValueError as error:
            print(error)

        except OSError:
            print("Gagal menyimpan data tugas")

    def do_split(self, _: str) -> None:
        """Bagi rata semua tugas ke anggota"""

        try:
            self.__task_allocator.split_tasks()

            members = self.__task_allocator.get_members()

            print(
                f"Tugas berhasil dibagi ke {len(members)} anggota"
            )

        except ValueError as error:
            print(error)

        except OSError:
            print("Gagal menyimpan pembagian tugas")

    def do_allocation(self, _: str) -> None:
        """Tampilkan pembagian tugas"""

        members = self.__task_allocator.get_members()
        tasks = self.__task_allocator.get_tasks()

        allocation = self.__task_allocator.get_allocation()

        if not members and not tasks:
            print("Anggota dan tugas masih kosong.")
            return

        if not allocation:
            print("Jadwal masih kosong.")
            return

        show_allocation(allocation)

    def do_exit(self, _: str) -> bool:
        """Keluar dari aplikasi"""

        print("Sampai jumpa!")
        return True

    def do_EOF(self, _: str) -> bool:
        """Keluar ketika input berakhir"""

        print()
        return True

    def emptyline(self) -> None:
        """Abaikan input kosong"""

        pass

    def default(self, line: str) -> None:
        """Menangani perintah yang tidak dikenal"""

        print("Perintah tidak dikenal. Ketik help.")


def show_allocation(allocation: dict[str, str]):
    for task, member in allocation.items():
        print(f"{task}: {member}")
