from tasplit.cli import CLI
from tasplit.core import TaskAllocator


def main():
    try:
        task_allocator = TaskAllocator()
        CLI(task_allocator).cmdloop()
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")
    except (OSError, ValueError) as error:
        print(f"Gagal membaca data: {error}")


if __name__ == "__main__":
    main()