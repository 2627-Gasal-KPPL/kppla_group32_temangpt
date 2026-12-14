from collections import Counter

from tasplit.storage import DataStorage


class TaskAllocator:
    def __init__(self):
        self._storage = DataStorage()
        self._storage.load_data()

    def add_member(self, member: str) -> None:
        member = member.strip()

        if not member:
            raise ValueError("Nama anggota tidak boleh kosong")

        if any(
            name.casefold() == member.casefold()
            for name in self._storage.members
        ):
            raise ValueError("Anggota sudah ada")

        self._storage.members.append(member)

        try:
            self._storage.save_data()
        except (OSError, ValueError):
            self._storage.members.pop()
            raise

    def add_task(self, task: str) -> None:
        task = task.strip()

        if not task:
            raise ValueError("Judul tugas tidak boleh kosong")

        if any(
            title.casefold() == task.casefold()
            for title in self._storage.tasks
        ):
            raise ValueError("Tugas sudah ada")

        self._storage.tasks.append(task)

        try:
            self._storage.save_data()
        except (OSError, ValueError):
            self._storage.tasks.pop()
            raise

    def split_tasks(self) -> dict[str, str]:
        members = self.get_members()
        tasks = self.get_tasks()

        if not members and not tasks:
            raise ValueError(
                "Belum ada anggota dan tugas, "
                "silakan ditambahkan terlebih dahulu"
            )

        if not members:
            raise ValueError("Belum ada anggota")

        if not tasks:
            raise ValueError("Belum ada tugas")

        # Menyimpan salinan pembagian sebelumnya
        previous_allocation = self._storage.allocation.copy()

        # Menghitung jumlah tugas setiap anggota
        counts = Counter(self._storage.allocation.values())

        # Membagi tugas yang belum memiliki pemilik
        for task in tasks:
            if task not in self._storage.allocation:
                owner = min(members, key=counts.__getitem__)

                self._storage.allocation[task] = owner
                counts[owner] += 1

        # Menyimpan hasil pembagian ke JSON
        try:
            self._storage.save_data()
        except (OSError, ValueError):
            self._storage.allocation = previous_allocation
            raise

        return self._storage.allocation.copy()

    def get_members(self) -> list[str]:
        return self._storage.members.copy()

    def get_tasks(self) -> list[str]:
        return self._storage.tasks.copy()

    def get_allocation(self) -> dict[str, str]:
        return self._storage.allocation.copy()
