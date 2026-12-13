class DataStorage:
    def load_data(self) -> None:
        pass

    def save_data(self) -> None:
        pass


class TaskAllocator:
    def add_member(self, member: str) -> None:
        pass

    def add_task(self, task: str) -> None:
        pass

    def split_tasks(self) -> dict[str, str]:
        return {}

    def get_members(self) -> list[str]:
        return []

    def get_tasks(self) -> list[str]:
        return []


def show_allocation(allocation: dict[str, str]):
    pass


def main():
    pass


if __name__ == "__main__":
    main()
