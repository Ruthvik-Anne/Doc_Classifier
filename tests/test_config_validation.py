import pytest
import yaml
from pathlib import Path
from smart_organizer.config import Config

@pytest.fixture
def temp_config_file(tmp_path):
    config_file = tmp_path / "config.yaml"
    return config_file

def create_config_with_content(file_path, content):
    with open(file_path, 'w') as f:
        f.write(content)

def test_valid_yaml_loads_correctly(temp_config_file, monkeypatch):
    valid_yaml = """
watch_directory: "/tmp/watch"
organized_directory: "/tmp/organized"
use_ai: true
confidence_threshold: 0.8
categories:
  Documents: ["pdf", "txt"]
models:
  whisper: "tiny"
    """
    create_config_with_content(temp_config_file, valid_yaml)

    # We must mock sys.modules for uninstalled heavy dependencies to ensure Config can be instantiated,
    # but the config validation logic is pure python. Actually config module has no heavy dependencies at import.
    config = Config(str(temp_config_file))

    assert config.get('watch_directory') == "/tmp/watch"
    assert config.get('use_ai') is True

def test_invalid_yaml_raises_error_not_dict(temp_config_file):
    invalid_yaml = "- just a list\n- not a dict"
    create_config_with_content(temp_config_file, invalid_yaml)

    with pytest.raises(ValueError, match="Configuration root must be a dictionary"):
        Config(str(temp_config_file))

def test_invalid_yaml_raises_error_watch_dir(temp_config_file):
    invalid_yaml = """
watch_directory:
  - list
  - instead
  - of string
    """
    create_config_with_content(temp_config_file, invalid_yaml)

    with pytest.raises(ValueError, match="'watch_directory' must be a string"):
        Config(str(temp_config_file))

def test_invalid_yaml_raises_error_use_ai(temp_config_file):
    invalid_yaml = """
use_ai: "true string instead of bool"
    """
    create_config_with_content(temp_config_file, invalid_yaml)

    with pytest.raises(ValueError, match="'use_ai' must be a boolean"):
        Config(str(temp_config_file))

def test_invalid_yaml_raises_error_categories(temp_config_file):
    invalid_yaml = """
categories:
  Documents: "pdf, txt" # string instead of list
    """
    create_config_with_content(temp_config_file, invalid_yaml)

    with pytest.raises(ValueError, match="Category 'Documents' must have a list of extensions"):
        Config(str(temp_config_file))

def test_invalid_yaml_raises_error_categories_ext(temp_config_file):
    invalid_yaml = """
categories:
  Documents: [123, 456] # ints instead of string
    """
    create_config_with_content(temp_config_file, invalid_yaml)

    with pytest.raises(ValueError, match="Extension '123' in category 'Documents' must be a string"):
        Config(str(temp_config_file))
