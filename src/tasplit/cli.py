import cmd

from tasplit.core import TaskAllocator


class CLI(cmd.Cmd):
    prompt = "tasplit> "

    def __init__(self, task_allocator: TaskAllocator):
        super().__init__()

        self.__task_allocator = task_allocator
        self.__task_allocation: None | dict[str, str] = None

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

        members = self.__task_allocator.get_members()
        tasks = self.__task_allocator.get_tasks()

        if not tasks and not members:
            print(
                "Belum ada anggota dan tugas, "
                "silakan ditambahkan terlebih dahulu"
            )
            return

        if not tasks:
            print("Belum ada tugas")
            return

        if not members:
            print("Belum ada anggota")
            return

        self.__task_allocation = (
            self.__task_allocator.split_tasks()
        )

        print(
            f"Tugas berhasil dibagi ke {len(members)} anggota"
        )

    def do_allocation(self, _: str) -> None:
        """Tampilkan pembagian tugas"""

        members = self.__task_allocator.get_members()
        tasks = self.__task_allocator.get_tasks()

        if not members and not tasks:
            print("Anggota dan tugas masih kosong.")
            return

        print(f"Anggota: {', '.join(members)}" if members else "Anggota masih kosong.")
        print(f"Tugas: {', '.join(tasks)}" if tasks else "Tugas masih kosong.")
        print()

        if self.__task_allocation is None:
            print("Jadwal masih kosong.")
            return

        print("Pembagian Tugas")
        show_allocation(self.__task_allocation)
        print()

        if unassigned_members := get_unassigned_members(
            self.__task_allocation, members
        ):
            print(f"Anggota belum mendapat tugas: {', '.join(unassigned_members)}")

        if unassigned_tasks := get_unassigned_tasks(self.__task_allocation, tasks):
            print(f"Tugas belum dipasangkan anggota: {', '.join(unassigned_tasks)}")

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
        print(f"{task} -> {member}")


def get_unassigned_members(allocation: dict[str, str], members: list[str]):
    return [m for m in members if m not in allocation.values()]


def get_unassigned_tasks(allocation: dict[str, str], tasks: list[str]):
    return [t for t in tasks if t not in allocation]
