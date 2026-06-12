from pathlib import Path
import shutil

from smart_organizer.config import Config
from smart_organizer.organizer import SmartFileOrganizer


def test_get_category_by_extension(monkeypatch):
    cfg = Config()
    config_dict = cfg.config.copy()
    config_dict['categories'] = {
        'Documents': ['pdf'],
        'Images': ['jpg'],
        'Audio': ['mp3']
    }
    monkeypatch.setattr(cfg, 'config', config_dict)
    org = SmartFileOrganizer(cfg)

    assert org.get_category_by_extension(Path('file.pdf')) == 'Documents'
    assert org.get_category_by_extension(Path('image.jpg')) == 'Images'
    assert org.get_category_by_extension(Path('song.mp3')) == 'Audio'


def test_organize_file_makes_destination(tmp_path, monkeypatch):
    # Prepare config to use temp directories
    cfg = Config()
    config_dict = cfg.config.copy()
    config_dict['watch_directory'] = str(tmp_path)
    config_dict['organized_directory'] = str(tmp_path / '_organized')
    config_dict['use_ai'] = False
    config_dict['categories'] = {'Images': ['jpg']}
    monkeypatch.setattr(cfg, 'config', config_dict)

    org = SmartFileOrganizer(cfg)

    # Create a sample file
    src = tmp_path / 'image.jpg'
    src.write_bytes(b"fake")

    # Monkeypatch detector to return image mime type
    monkeypatch.setattr(org.detector, 'detect', lambda p: {'mime_type': 'image/jpeg', 'extension': 'jpg'})

    dest = org.organize_file(src)
    assert dest.exists()
    assert dest.parent.name in ('Images', 'Others')

    # Cleanup any temp organized folder if created
    if (tmp_path / '_organized').exists():
        shutil.rmtree(tmp_path / '_organized')
