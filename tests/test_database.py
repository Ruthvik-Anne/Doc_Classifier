import pytest
from pathlib import Path
from smart_organizer.database import FileDatabase
import sqlite3

def test_database_initialization_failure_raises_exception():
    # Attempt to initialize database in an invalid directory to force an OperationalError
    invalid_db_path = Path("/this/path/does/not/exist/db.sqlite")

    with pytest.raises(Exception):
        db = FileDatabase(invalid_db_path)
