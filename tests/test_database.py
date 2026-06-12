import sqlite3
from unittest.mock import patch
from pathlib import Path
from smart_organizer.database import FileDatabase

def test_init_database_error(capsys, tmp_path):
    db_path = tmp_path / "test.db"

    with patch('sqlite3.connect', side_effect=sqlite3.OperationalError("Mocked database error")):
        # Creating FileDatabase calls init_database()
        db = FileDatabase(db_path)

    captured = capsys.readouterr()
    assert "❌ CRITICAL DATABASE ERROR: Mocked database error" in captured.out
