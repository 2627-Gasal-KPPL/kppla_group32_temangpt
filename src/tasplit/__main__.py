from tasplit.cli import CLI


class TaskAllocatorMock:
    def add_member(self, member: str) -> None:
        pass

    def add_task(self, task: str) -> None:
        pass

    def split_tasks(self) -> dict[str, str]:
        return {
            "buat CLI": "Atma",
            "Buat allocator": "Nanda",
        }

    def get_members(self) -> list[str]:
        return ["Atma", "Nanda"]

    def get_tasks(self) -> list[str]:
        return ["buat CLI", "Buat allocator"]


def main():
    task_allocator = TaskAllocatorMock()
    try:
        CLI(task_allocator).cmdloop()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
