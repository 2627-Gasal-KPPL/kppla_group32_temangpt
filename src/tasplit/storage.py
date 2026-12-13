import json
from pathlib import Path
from tempfile import NamedTemporaryFile


class DataStorage:
    def __init__(self):
        self.path = Path("tasplit.json")
        self.members: list[str] = []
        self.tasks: list[str] = []

    def load_data(self) -> None:
        try:
            data = json.loads(
                self.path.read_text(encoding="utf-8")
            )
        except FileNotFoundError:
            self.members = []
            self.tasks = []
            return

        # Validasi struktur JSON
        if not isinstance(data, dict) or set(data) != {
            "members", "tasks"
        }:
            raise ValueError("Format tasplit.json tidak sesuai")

        # Validasi isi anggota dan tugas
        for key, items in data.items():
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

        self.members = data["members"]
        self.tasks = data["tasks"]

    def save_data(self) -> None:
        data = {
            "members": self.members,
            "tasks": self.tasks,
        }

        # Menyimpan data melalui file sementara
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
