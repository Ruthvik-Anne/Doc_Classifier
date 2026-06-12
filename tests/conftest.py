import sys
from unittest.mock import MagicMock
sys.modules['tqdm'] = MagicMock()
# Make tqdm iterable
def mock_tqdm(iterable, *args, **kwargs):
    return iterable
sys.modules['tqdm'].tqdm = mock_tqdm
sys.modules['magic'] = MagicMock()
sys.modules['cv2'] = MagicMock()
sys.modules['mediapipe'] = MagicMock()
sys.modules['mediapipe.tasks'] = MagicMock()
sys.modules['mediapipe.tasks.python'] = MagicMock()
sys.modules['fitz'] = MagicMock()
sys.modules['docx'] = MagicMock()
sys.modules['keybert'] = MagicMock()
# Mock KeyBERT to return tuples
def mock_keybert(*args, **kwargs):
    mock_model = MagicMock()
    mock_model.extract_keywords.return_value = [('financial results', 0.9)]
    return mock_model
sys.modules['keybert'].KeyBERT = mock_keybert
sys.modules['sentence_transformers'] = MagicMock()
sys.modules['torch'] = MagicMock()
sys.modules['transformers'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['whisper'] = MagicMock()

# Mock watchdog and FileSystemEventHandler
import watchdog
sys.modules['watchdog'] = MagicMock()
watchdog_events = MagicMock()
class MockFileSystemEventHandler:
    pass
watchdog_events.FileSystemEventHandler = MockFileSystemEventHandler
sys.modules['watchdog.events'] = watchdog_events
sys.modules['watchdog.observers'] = MagicMock()

import yaml
import pytest
@pytest.fixture(autouse=True)
def mock_yaml_safe_load(monkeypatch):
    def mock_safe_load(f):
        return {
            'watch_directory': 'mock_watch',
            'organized_directory': 'mock_org',
            'use_ai': False,
            'confidence_threshold': 0.5,
            'models': {},
            'categories': {'Images': ['jpg', 'jpeg'], 'Documents': ['pdf'], 'Audio': ['mp3']},
            'database': {'name': 'test.db'}
        }
    monkeypatch.setattr(yaml, 'safe_load', mock_safe_load)
