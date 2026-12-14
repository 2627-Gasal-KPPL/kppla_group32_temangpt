import subprocess
import sys
from pathlib import Path

from tasplit.cli import CLI
from tasplit.core import TaskAllocator


def make_cli() -> CLI:
    return CLI(TaskAllocator())


def test_cli_add_member_valid_and_trimmed(capsys):
    cli = make_cli()
    cli.onecmd("add_member   Atma  ")

    assert capsys.readouterr().out.strip() == "Anggota Atma ditambahkan"


def test_cli_add_member_empty(capsys):
    cli = make_cli()
    cli.onecmd("add_member   ")

    assert capsys.readouterr().out.strip() == "Nama anggota tidak boleh kosong"


def test_cli_add_member_duplicate(capsys):
    cli = make_cli()
    cli.onecmd("add_member Atma")
    capsys.readouterr()

    cli.onecmd("add_member atma")
    assert capsys.readouterr().out.strip() == "Anggota sudah ada"


def test_cli_add_member_os_error(capsys, monkeypatch):
    allocator = TaskAllocator()

    def fail_save():
        raise OSError("disk full")

    monkeypatch.setattr(allocator._storage, "save_data", fail_save)
    cli = CLI(allocator)
    cli.onecmd("add_member Atma")

    assert capsys.readouterr().out.strip() == "Gagal menyimpan data anggota"


def test_cli_add_task_valid(capsys):
    cli = make_cli()
    cli.onecmd("add_task Bab 1")

    assert capsys.readouterr().out.strip() == "Tugas Bab 1 ditambahkan"


def test_cli_add_task_empty(capsys):
    cli = make_cli()
    cli.onecmd("add_task   ")

    assert capsys.readouterr().out.strip() == "Judul tugas tidak boleh kosong"


def test_cli_add_task_duplicate(capsys):
    cli = make_cli()
    cli.onecmd("add_task Bab 1")
    capsys.readouterr()

    cli.onecmd("add_task bab 1")
    assert capsys.readouterr().out.strip() == "Tugas sudah ada"


def test_cli_add_task_os_error(capsys, monkeypatch):
    allocator = TaskAllocator()

    def fail_save():
        raise OSError("disk full")

    monkeypatch.setattr(allocator._storage, "save_data", fail_save)
    cli = CLI(allocator)
    cli.onecmd("add_task Bab 1")

    assert capsys.readouterr().out.strip() == "Gagal menyimpan data tugas"


def test_cli_split_empty_members_and_tasks(capsys):
    cli = make_cli()
    cli.onecmd("split")

    assert (
        capsys.readouterr().out.strip()
        == "Belum ada anggota dan tugas, silakan ditambahkan terlebih dahulu"
    )


def test_cli_split_no_tasks(capsys):
    cli = make_cli()
    cli.onecmd("add_member Atma")
    capsys.readouterr()

    cli.onecmd("split")
    assert capsys.readouterr().out.strip() == "Belum ada tugas"


def test_cli_split_no_members(capsys):
    cli = make_cli()
    cli.onecmd("add_task Bab 1")
    capsys.readouterr()

    cli.onecmd("split")
    assert capsys.readouterr().out.strip() == "Belum ada anggota"


def test_cli_split_valid(capsys):
    cli = make_cli()
    cli.onecmd("add_member Atma")
    cli.onecmd("add_member Nanda")
    cli.onecmd("add_task Bab 1")
    cli.onecmd("add_task Bab 2")
    capsys.readouterr()

    cli.onecmd("split")
    assert capsys.readouterr().out.strip() == "Tugas berhasil dibagi ke 2 anggota"


def test_cli_allocation_empty_members_and_tasks(capsys):
    cli = make_cli()
    cli.onecmd("allocation")

    assert capsys.readouterr().out.strip() == "Anggota dan tugas masih kosong."


def test_cli_allocation_before_split(capsys):
    cli = make_cli()
    cli.onecmd("add_member Atma")
    capsys.readouterr()

    cli.onecmd("allocation")
    out = capsys.readouterr().out
    assert "Anggota: Atma" in out
    assert "Tugas masih kosong." in out
    assert "Anggota belum mendapat tugas: Atma" in out


def test_cli_allocation_after_split(capsys):
    cli = make_cli()
    cli.onecmd("add_member Atma")
    cli.onecmd("add_task Bab 1")
    cli.onecmd("split")
    capsys.readouterr()

    cli.onecmd("allocation")
    out = capsys.readouterr().out
    assert "Anggota: Atma" in out
    assert "Tugas: Bab 1" in out
    assert "Pembagian Tugas" in out
    assert "Bab 1 -> Atma" in out


def test_cli_unknown_command_and_emptyline(capsys):
    cli = make_cli()
    cli.onecmd("unknown_cmd")
    assert capsys.readouterr().out.strip() == "Perintah tidak dikenal. Ketik help."

    cli.onecmd("")
    assert capsys.readouterr().out == ""


def test_cli_exit_and_eof(capsys):
    cli = make_cli()
    assert cli.onecmd("exit") is True
    assert capsys.readouterr().out.strip() == "Sampai jumpa!"

    assert cli.onecmd("EOF") is True
    assert capsys.readouterr().out == "\n"


def test_e2e_persistence_across_sessions(isolated_cwd):
    first_run = subprocess.run(
        [sys.executable, "-m", "tasplit"],
        input="add_member Atma\nadd_member Nanda\nadd_task Bab 1\nadd_task Bab 2\nexit\n",
        text=True,
        capture_output=True,
        cwd=isolated_cwd,
        check=True,
    )
    assert "Anggota Atma ditambahkan" in first_run.stdout
    assert "Tugas Bab 2 ditambahkan" in first_run.stdout
    assert "Sampai jumpa!" in first_run.stdout

    second_run = subprocess.run(
        [sys.executable, "-m", "tasplit"],
        input="split\nallocation\nexit\n",
        text=True,
        capture_output=True,
        cwd=isolated_cwd,
        check=True,
    )
    assert "Tugas berhasil dibagi ke 2 anggota" in second_run.stdout
    assert "Bab 1 ->" in second_run.stdout
    assert "Bab 2 ->" in second_run.stdout


def test_e2e_corrupt_json_exits_cleanly_without_traceback(isolated_cwd):
    Path("tasplit.json").write_text("{corrupt", encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-m", "tasplit"],
        check=False,
        input="",
        text=True,
        capture_output=True,
        cwd=isolated_cwd,
    )

    assert result.returncode != 0
    assert "Gagal membaca data:" in result.stdout
    assert "Traceback" not in result.stderr
