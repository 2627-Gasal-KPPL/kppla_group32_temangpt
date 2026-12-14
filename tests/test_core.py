from collections import Counter

import pytest

from tasplit.core import TaskAllocator


def test_add_member_valid_trims_and_persists(isolated_cwd):
    allocator = TaskAllocator()
    allocator.add_member("  Atma  ")

    assert allocator.get_members() == ["Atma"]
    assert TaskAllocator().get_members() == ["Atma"]


@pytest.mark.parametrize("bad_name", ["", "   ", "\t\n"])
def test_add_member_empty_raises(bad_name):
    allocator = TaskAllocator()
    with pytest.raises(ValueError, match="Nama anggota tidak boleh kosong"):
        allocator.add_member(bad_name)


def test_add_member_case_insensitive_duplicate_raises():
    allocator = TaskAllocator()
    allocator.add_member("Atma")

    with pytest.raises(ValueError, match="Anggota sudah ada"):
        allocator.add_member(" ATMA ")


def test_add_member_rolls_back_on_save_error(monkeypatch):
    allocator = TaskAllocator()

    def fail_save():
        raise OSError("disk full")

    monkeypatch.setattr(allocator._storage, "save_data", fail_save)

    with pytest.raises(OSError):
        allocator.add_member("Atma")

    assert allocator.get_members() == []


def test_add_task_valid_trims_and_persists(isolated_cwd):
    allocator = TaskAllocator()
    allocator.add_task("  Bab 1  ")

    assert allocator.get_tasks() == ["Bab 1"]
    assert TaskAllocator().get_tasks() == ["Bab 1"]


@pytest.mark.parametrize("bad_title", ["", "   ", "\t\n"])
def test_add_task_empty_raises(bad_title):
    allocator = TaskAllocator()
    with pytest.raises(ValueError, match="Judul tugas tidak boleh kosong"):
        allocator.add_task(bad_title)


def test_add_task_case_insensitive_duplicate_raises():
    allocator = TaskAllocator()
    allocator.add_task("Bab 1")

    with pytest.raises(ValueError, match="Tugas sudah ada"):
        allocator.add_task(" bab 1 ")


def test_add_task_rolls_back_on_save_error(monkeypatch):
    allocator = TaskAllocator()

    def fail_save():
        raise OSError("disk full")

    monkeypatch.setattr(allocator._storage, "save_data", fail_save)

    with pytest.raises(OSError):
        allocator.add_task("Bab 1")

    assert allocator.get_tasks() == []


def test_split_tasks_empty_members_and_tasks_raises():
    allocator = TaskAllocator()
    with pytest.raises(
        ValueError,
        match="Belum ada anggota dan tugas, silakan ditambahkan terlebih dahulu",
    ):
        allocator.split_tasks()


def test_split_tasks_no_members_raises():
    allocator = TaskAllocator()
    allocator.add_task("Bab 1")

    with pytest.raises(ValueError, match="Belum ada anggota"):
        allocator.split_tasks()


def test_split_tasks_no_tasks_raises():
    allocator = TaskAllocator()
    allocator.add_member("Atma")

    with pytest.raises(ValueError, match="Belum ada tugas"):
        allocator.split_tasks()


@pytest.mark.parametrize(
    "num_members, num_tasks",
    [
        (3, 3),  # tasks == members
        (4, 2),  # tasks < members
        (2, 5),  # tasks > members
        (3, 100),  # large task count
    ],
)
def test_split_tasks_distributes_evenly(num_members, num_tasks):
    allocator = TaskAllocator()
    members = [f"Member {i}" for i in range(num_members)]
    tasks = [f"Task {i}" for i in range(num_tasks)]

    for m in members:
        allocator.add_member(m)
    for t in tasks:
        allocator.add_task(t)

    allocation = allocator.split_tasks()

    assert set(allocation.keys()) == set(tasks)
    assert set(allocation.values()).issubset(set(members))

    counts = Counter(allocation.values())
    loads = [counts[m] for m in members]
    assert max(loads) - min(loads) <= 1


def test_split_tasks_resplit_preserves_existing_owners():
    allocator = TaskAllocator()
    allocator.add_member("Atma")
    allocator.add_member("Nanda")
    allocator.add_task("Bab 1")
    allocator.add_task("Bab 2")

    first = allocator.split_tasks()
    allocator.add_task("Bab 3")
    second = allocator.split_tasks()

    assert second["Bab 1"] == first["Bab 1"]
    assert second["Bab 2"] == first["Bab 2"]
    assert "Bab 3" in second


def test_getters_and_split_return_defensive_copies():
    allocator = TaskAllocator()
    allocator.add_member("Atma")
    allocator.add_task("Bab 1")

    members = allocator.get_members()
    tasks = allocator.get_tasks()
    allocation = allocator.split_tasks()

    members.append("Intruder")
    tasks.append("Fake Task")
    allocation["Bab 1"] = "Intruder"

    assert allocator.get_members() == ["Atma"]
    assert allocator.get_tasks() == ["Bab 1"]
    assert allocator.split_tasks()["Bab 1"] == "Atma"
