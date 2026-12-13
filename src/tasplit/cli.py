import cmd
import shlex

from tasplit.core import TaskAllocator


class CLI(cmd.Cmd):
    prompt = "tasplit> "

    def __init__(self, task_allocator: TaskAllocator):
        super().__init__()

        self.__task_allocator = task_allocator
        self.__task_allocation: None | dict[str, str] = None

    def do_add_member(self, arg: str) -> None:
        """Tambah anggota: add_member <nama anggota>"""

        args = shlex.split(arg)
        if not args:
            print("Nama anggota tidak boleh kosong")
            return

        name = args[0]

        members = self.__task_allocator.get_members()
        if name in members:
            print("Anggota sudah ada")
            return

        self.__task_allocator.add_member(name)
        print(f"Anggota {name} ditambahkan")

    def do_add_task(self, arg: str) -> None:
        """Tambah tugas: add_task <judul tugas>"""

        args = shlex.split(arg)
        if not args:
            print("Judul tugas tidak boleh kosong")
            return

        task = args[0]

        tasks = self.__task_allocator.get_members()
        if task in tasks:
            print("Tugas sudah ada")
            return

        self.__task_allocator.add_task(task)
        print(f"Tugas {task} ditambahkan")

    def do_split(self, _: str) -> None:
        """Bagi rata semua tugas ke anggota"""

        members = self.__task_allocator.get_members()
        tasks = self.__task_allocator.get_tasks()

        if not tasks and not members:
            print("Belum ada anggota dan tugas, silahkan ditambahkan terlebih dahulu")
            return
        if not tasks:
            print("Belum ada anggota")
            return
        if not members:
            print("Belum ada tugas")
            return

        self.__task_allocation = self.__task_allocator.split_tasks()

        print(f"Tugas berhasil dibagi ke {len(members)} anggota")

    def do_allocation(self, _: str) -> None:
        """Tampilkan pembagian tugas"""

        members = self.__task_allocator.get_members()
        tasks = self.__task_allocator.get_tasks()

        if not members and not tasks:
            print("Anggota dan tugas masih kosong")
            return

        if self.__task_allocation is None:
            print("Jadwal masih kosong")
            return

        show_allocation(self.__task_allocation)


def show_allocation(allocation: dict[str, str]):
    for task, member in allocation.items():
        print(f"{task}: {member}")
