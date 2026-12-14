import json
from pathlib import Path

import pytest

from tasplit.storage import DataStorage


def test_load_data_missing_file_initializes_empty(isolated_cwd):
    storage = DataStorage()
    storage.load_data()

    assert storage.members == []
    assert storage.tasks == []


def test_load_data_valid_json_trims_whitespace(isolated_cwd):
    Path("tasplit.json").write_text(
        json.dumps(
            {
                "members": ["  Atma  ", "Nanda"],
                "tasks": [" Bab 1 ", "Bab 2"],
            }
        ),
        encoding="utf-8",
    )

    storage = DataStorage()
    storage.load_data()

    assert storage.members == ["Atma", "Nanda"]
    assert storage.tasks == ["Bab 1", "Bab 2"]


def test_load_data_malformed_json_raises_value_error(isolated_cwd):
    Path("tasplit.json").write_text("{invalid json", encoding="utf-8")

    storage = DataStorage()
    with pytest.raises(ValueError):
        storage.load_data()


@pytest.mark.parametrize(
    "payload, expected_msg",
    [
        ([], "Format tasplit.json tidak sesuai"),
        ("text", "Format tasplit.json tidak sesuai"),
        ({"members": []}, "Format tasplit.json tidak sesuai"),
        (
            {"members": [], "tasks": [], "extra": []},
            "Format tasplit.json tidak sesuai",
        ),
        ({"members": "Atma", "tasks": []}, "members harus berupa daftar"),
        ({"members": [], "tasks": 123}, "tasks harus berupa daftar"),
        ({"members": [""], "tasks": []}, "Data members tidak valid"),
        ({"members": ["   "], "tasks": []}, "Data members tidak valid"),
        ({"members": [123], "tasks": []}, "Data members tidak valid"),
        ({"members": [], "tasks": [""]}, "Data tasks tidak valid"),
        ({"members": [], "tasks": [None]}, "Data tasks tidak valid"),
        ({"members": ["Atma", "atma"], "tasks": []}, "Data members duplikat"),
        (
            {"members": [], "tasks": ["Bab 1", " bab 1 "]},
            "Data tasks duplikat",
        ),
    ],
)
def test_load_data_invalid_structure_or_items(isolated_cwd, payload, expected_msg):
    Path("tasplit.json").write_text(json.dumps(payload), encoding="utf-8")

    storage = DataStorage()
    with pytest.raises(ValueError, match=expected_msg):
        storage.load_data()


def test_save_data_roundtrip_and_no_leftover_temp_files(isolated_cwd):
    storage = DataStorage()
    storage.members = ["Atma", "Nanda"]
    storage.tasks = ["Bab 1", "Bab 2: Pembahasan"]
    storage.save_data()

    reloaded = DataStorage()
    reloaded.load_data()

    assert reloaded.members == ["Atma", "Nanda"]
    assert reloaded.tasks == ["Bab 1", "Bab 2: Pembahasan"]
    assert sorted(p.name for p in isolated_cwd.iterdir()) == ["tasplit.json"]
