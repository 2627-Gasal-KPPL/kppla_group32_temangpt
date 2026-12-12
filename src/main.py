from dataclasses import dataclass, field
from pathlib import Path


class DataStorage:
    def __init__(self, filepath: Path) -> None:
        pass

    def load_data(self) -> None:
        pass

    def save_data(self) -> None:
        pass


@dataclass
class TaskAllocator:
    members: list[str] = field(default_factory=list)
    tasks: list[str] = field(default_factory=list)

    def add_member(self, member: str) -> None:
        pass

    def add_task(self, task: str) -> None:
        pass

    def split_tasks(self) -> dict[str, str]:
        pass


def show_allocation(allocation: dict[str, str]):
    pass


def main():
    pass


if __name__ == "__main__":
    main()
