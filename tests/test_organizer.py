from pathlib import Path
import shutil

from smart_organizer.config import Config
from smart_organizer.organizer import SmartFileOrganizer


def test_get_category_by_extension():
    cfg = Config()
    org = SmartFileOrganizer(cfg)

    assert org.get_category_by_extension(Path('file.pdf')) == 'Documents'
    assert org.get_category_by_extension(Path('image.jpg')) == 'Images'
    assert org.get_category_by_extension(Path('song.mp3')) == 'Audio'


def test_organize_file_makes_destination(tmp_path, monkeypatch):
    # Prepare config to use temp directories
    cfg = Config()
    cfg.config['watch_directory'] = str(tmp_path)
    cfg.config['organized_directory'] = str(tmp_path / '_organized')

    # Disable AI for speed
    cfg.config['use_ai'] = False

    org = SmartFileOrganizer(cfg)

    # Create a sample file
    src = tmp_path / 'image.jpg'
    src.write_bytes(b"fake")

    # Monkeypatch detector to return image mime type
    monkeypatch.setattr(org.detector, 'detect', lambda p: {'mime_type': 'image/jpeg'})

    dest = org.organize_file(src)
    assert dest.exists()
    assert dest.parent.name in ('Images', 'Others')

    # Cleanup any temp organized folder if created
    if (tmp_path / '_organized').exists():
        shutil.rmtree(tmp_path / '_organized')


def test_organize_all(tmp_path, monkeypatch):
    # Setup mock config
    cfg = Config()
    cfg.config['watch_directory'] = str(tmp_path)
    cfg.config['organized_directory'] = str(tmp_path) # Testing in-place organization
    cfg.config['categories'] = {'Images': ['jpg'], 'Documents': ['pdf']}

    org = SmartFileOrganizer(cfg)

    # Setup directories and files
    # 1. Valid unorganized file
    valid_file = tmp_path / 'valid.jpg'
    valid_file.write_bytes(b"data")

    # 2. Hidden file (should be skipped)
    hidden_file = tmp_path / '.hidden.jpg'
    hidden_file.write_bytes(b"data")

    # 3. Database file (should be skipped)
    db_file = tmp_path / 'file_index.db'
    db_file.write_bytes(b"data")

    # 4. File in a category folder (should be skipped)
    img_dir = tmp_path / 'Images'
    img_dir.mkdir()
    cat_file = img_dir / 'already_organized.jpg'
    cat_file.write_bytes(b"data")

    # 5. File in built-in Others folder (should be skipped)
    others_dir = tmp_path / 'Others'
    others_dir.mkdir()
    others_file = others_dir / 'other_file.txt'
    others_file.write_bytes(b"data")

    # 6. File in random unorganized subfolder
    sub_dir = tmp_path / 'random_folder'
    sub_dir.mkdir()
    sub_file = sub_dir / 'nested.pdf'
    sub_file.write_bytes(b"data")

    # Track calls to organize_file
    organized_files = []

    def mock_organize_file(file_path, use_ai=None):
        organized_files.append(file_path)
        return file_path

    monkeypatch.setattr(org, 'organize_file', mock_organize_file)

    # Run organization
    org.organize_all(use_ai=False)

    # Verify exactly the right files were processed
    # Note: os.walk order is not guaranteed, so sort or convert to set
    assert len(organized_files) == 2
    assert {str(f) for f in organized_files} == {str(valid_file), str(sub_file)}
