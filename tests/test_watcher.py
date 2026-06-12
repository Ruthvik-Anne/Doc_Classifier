from pathlib import Path
from unittest.mock import MagicMock
import pytest
from smart_organizer.watcher import FileEventHandler
from smart_organizer.config import Config
from smart_organizer.organizer import SmartFileOrganizer

def create_handler(patterns):
    mock_config = MagicMock(spec=Config)
    mock_config.get.side_effect = lambda k, default=None: {
        'watcher.ignore_patterns': patterns,
        'watcher.debounce_seconds': 2
    }.get(k, default)

    mock_organizer = MagicMock(spec=SmartFileOrganizer)
    return FileEventHandler(mock_organizer, mock_config)

def test_should_ignore_basic_patterns():
    handler = create_handler(['*.tmp', 'temp_*', '.DS_Store'])

    # Suffix
    assert handler.should_ignore(Path("test.tmp")) is True
    assert handler.should_ignore(Path("dir/test.tmp")) is True

    # Prefix
    assert handler.should_ignore(Path("temp_file.txt")) is True

    # Substring
    assert handler.should_ignore(Path("some_dir/.DS_Store")) is True
    assert handler.should_ignore(Path(".DS_Store/file.txt")) is True

    # Negative cases
    assert handler.should_ignore(Path("test.txt")) is False
    assert handler.should_ignore(Path("tempfile.txt")) is False

def test_should_ignore_empty_patterns():
    handler = create_handler([])
    assert handler.should_ignore(Path("test.tmp")) is False
    assert handler.should_ignore(Path("temp_file.txt")) is False
    assert handler.should_ignore(Path(".DS_Store")) is False

def test_should_ignore_catch_all():
    handler = create_handler(['*'])
    assert handler.should_ignore(Path("test.tmp")) is True
    assert handler.should_ignore(Path("anything.txt")) is True
    assert handler.should_ignore(Path("nested/path/file.doc")) is True

def test_should_ignore_substring():
    # If the pattern is an exact string without wildcards, it's treated as a substring match
    handler = create_handler(['exact_name.ext'])
    assert handler.should_ignore(Path("exact_name.ext")) is True
    assert handler.should_ignore(Path("dir/exact_name.ext")) is True
    assert handler.should_ignore(Path("not_exact_name.ext")) is True # Matches because exact_name.ext is in it
    assert handler.should_ignore(Path("other.ext")) is False
