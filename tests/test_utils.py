import pytest
from pathlib import Path
from smart_organizer.utils import ensure_dir

def test_ensure_dir_creates_new_directory(tmp_path):
    new_dir = tmp_path / "new_folder"
    assert not new_dir.exists()

    ensure_dir(new_dir)

    assert new_dir.exists()
    assert new_dir.is_dir()

def test_ensure_dir_creates_nested_directories(tmp_path):
    nested_dir = tmp_path / "level1" / "level2" / "level3"
    assert not nested_dir.exists()

    ensure_dir(nested_dir)

    assert nested_dir.exists()
    assert nested_dir.is_dir()

def test_ensure_dir_existing_directory_no_error(tmp_path):
    existing_dir = tmp_path / "existing"
    existing_dir.mkdir()
    assert existing_dir.exists()

    ensure_dir(existing_dir)

    assert existing_dir.exists()

def test_ensure_dir_with_existing_file_raises_error(tmp_path):
    file_path = tmp_path / "file.txt"
    file_path.write_text("content")

    with pytest.raises(FileExistsError):
        ensure_dir(file_path)
