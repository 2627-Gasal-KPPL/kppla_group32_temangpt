from tasplit.cli import CLI
from tasplit.core import TaskAllocator


def main():
    try:
        task_allocator = TaskAllocator()
        CLI(task_allocator).cmdloop()
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")
        return 0
    except (OSError, ValueError) as error:
        print(f"Gagal membaca data: {error}")
        return 1
    return 0


if __name__ == "__main__":
    import sys

    sys.exit(main())
