from pathlib import Path
from unittest.mock import MagicMock

import pytest

from smart_organizer.watcher import FileEventHandler
from smart_organizer.config import Config
from smart_organizer.organizer import SmartFileOrganizer

@pytest.fixture
def mock_config():
    config = MagicMock(spec=Config)

    def get_mock(key, default=None):
        if key == 'watcher.ignore_patterns':
            return ['*.tmp', 'temp*', '.DS_Store']
        elif key == 'watcher.debounce_seconds':
            return 0
        return default

    config.get.side_effect = get_mock
    return config

@pytest.fixture
def mock_organizer():
    return MagicMock(spec=SmartFileOrganizer)

@pytest.fixture
def file_handler(mock_organizer, mock_config):
    return FileEventHandler(mock_organizer, mock_config)

def test_should_ignore_suffix(file_handler):
    assert file_handler.should_ignore(Path("file.tmp")) is True
    assert file_handler.should_ignore(Path("path/to/file.tmp")) is True

def test_should_ignore_prefix(file_handler):
    assert file_handler.should_ignore(Path("temp_file.txt")) is True
    assert file_handler.should_ignore(Path("path/to/temp_file.txt")) is True

def test_should_ignore_substring(file_handler):
    assert file_handler.should_ignore(Path(".DS_Store")) is True
    assert file_handler.should_ignore(Path("path/to/.DS_Store")) is True

def test_should_not_ignore_normal_file(file_handler):
    assert file_handler.should_ignore(Path("file.txt")) is False
    assert file_handler.should_ignore(Path("path/to/file.txt")) is False
    assert file_handler.should_ignore(Path("tem.txt")) is False

def test_on_created_directory(file_handler):
    event = MagicMock()
    event.is_directory = True
    file_handler.on_created(event)
    file_handler.organizer.organize_file.assert_not_called()

def test_on_created_ignored_file(file_handler):
    event = MagicMock()
    event.is_directory = False
    event.src_path = "file.tmp"
    file_handler.on_created(event)
    file_handler.organizer.organize_file.assert_not_called()

def test_on_created_file_does_not_exist(file_handler, monkeypatch):
    event = MagicMock()
    event.is_directory = False
    event.src_path = "file.txt"

    import time
    monkeypatch.setattr(time, "sleep", lambda x: None)

    from pathlib import Path
    monkeypatch.setattr(Path, "exists", lambda x: False)

    file_handler.on_created(event)
    file_handler.organizer.organize_file.assert_not_called()

def test_on_created_success(file_handler, monkeypatch, tmp_path):
    # Setup test file
    test_file = tmp_path / "test.txt"
    test_file.touch()

    event = MagicMock()
    event.is_directory = False
    event.src_path = str(test_file)

    import time
    monkeypatch.setattr(time, "sleep", lambda x: None)

    mock_new_path = MagicMock()
    mock_new_path.relative_to.return_value = tmp_path / "organized" / "test.txt"

    file_handler.organizer.organize_file.return_value = mock_new_path

    file_handler.on_created(event)

    file_handler.organizer.organize_file.assert_called_once_with(test_file, use_ai=True)

def test_on_created_exception(file_handler, monkeypatch, tmp_path, capsys):
    # Setup test file
    test_file = tmp_path / "test.txt"
    test_file.touch()

    event = MagicMock()
    event.is_directory = False
    event.src_path = str(test_file)

    import time
    monkeypatch.setattr(time, "sleep", lambda x: None)

    file_handler.organizer.organize_file.side_effect = Exception("Test Error")

    file_handler.on_created(event)

    # Check that error is printed
    captured = capsys.readouterr()
    assert "✗ Error organizing test.txt: Test Error" in captured.out
