import json
from pathlib import Path
from tempfile import NamedTemporaryFile


class DataStorage:
    def __init__(self):
        self.path = Path("tasplit.json")
        self.members: list[str] = []
        self.tasks: list[str] = []
        self.allocation: dict[str, str] = {}

    def load_data(self) -> None:
        try:
            data = json.loads(
                self.path.read_text(encoding="utf-8")
            )
        except FileNotFoundError:
            self.members = []
            self.tasks = []
            self.allocation = {}
            return

        # Validasi struktur JSON
        if not isinstance(data, dict):
            raise ValueError("Format tasplit.json tidak sesuai")

        if set(data) not in (
            {"members", "tasks"},
            {"members", "tasks", "allocation"}
        ):
            raise ValueError("Format tasplit.json tidak sesuai")

        # Validasi anggota dan tugas
        for key in ("members", "tasks"):
            items = data[key]

            if not isinstance(items, list):
                raise ValueError(f"{key} harus berupa daftar")

            seen = set()

            for index, item in enumerate(items):
                if not isinstance(item, str) or not item.strip():
                    raise ValueError(f"Data {key} tidak valid")

                item = item.strip()

                if item.casefold() in seen:
                    raise ValueError(f"Data {key} duplikat")

                seen.add(item.casefold())
                items[index] = item

        # Membaca hasil pembagian sebelumnya
        allocation = data.get("allocation", {})

        if not isinstance(allocation, dict):
            raise ValueError("Format allocation tidak valid")

        # Validasi hasil pembagian
        for task, member in allocation.items():
            if task not in data["tasks"]:
                raise ValueError("Tugas tidak ditemukan")

            if member not in data["members"]:
                raise ValueError("Anggota tidak ditemukan")

        self.members = data["members"]
        self.tasks = data["tasks"]
        self.allocation = allocation

    def save_data(self) -> None:
        data = {
            "members": self.members,
            "tasks": self.tasks,
            "allocation": self.allocation,
        }

        temp = None

        try:
            with NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.path.parent,
                delete=False
            ) as file:
                temp = Path(file.name)

                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=2
                )

            temp.replace(self.path)

        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)
