import sys
from unittest.mock import MagicMock

# Mock out external dependencies that are not available in the test environment
sys.modules['tqdm'] = MagicMock()
sys.modules['cv2'] = MagicMock()
sys.modules['mediapipe'] = MagicMock()
sys.modules['mediapipe.tasks'] = MagicMock()
sys.modules['mediapipe.tasks.python'] = MagicMock()
sys.modules['fitz'] = MagicMock()
sys.modules['docx'] = MagicMock()

# create a realistic mock for KeyBERT
class MockKeyBERT:
    def __init__(self, *args, **kwargs):
        pass
    def extract_keywords(self, text, *args, **kwargs):
        if len(text.strip()) < 50:
            return []
        return [("quarterly performance", 0.95)]
sys.modules['keybert'] = MagicMock()
sys.modules['keybert'].KeyBERT = MockKeyBERT

# create a realistic mock for SentenceTransformer
class MockSentenceTransformer:
    def __init__(self, *args, **kwargs):
        pass
    def encode(self, *args, **kwargs):
        return []
sys.modules['sentence_transformers'] = MagicMock()
sys.modules['sentence_transformers'].SentenceTransformer = MockSentenceTransformer

sys.modules['torch'] = MagicMock()
sys.modules['transformers'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['whisper'] = MagicMock()
sys.modules['magic'] = MagicMock()

# We MUST mock yaml because PyYAML is not globally available in the test runner's path
# But we mock it carefully so it's a functioning module mock that works for our tests.
mock_yaml = MagicMock()
def custom_safe_load(f):
    return {
        'watch_directory': 'test_watch',
        'organized_directory': 'test_organized',
        'use_ai': True,
        'watcher': {
            'ignore_patterns': ['*.tmp', 'temp*', '.DS_Store'],
            'debounce_seconds': 0
        },
        'categories': {
            'Documents': ["pdf"],
            'Images': ["jpg"],
            'Audio': ["mp3"]
        }
    }
mock_yaml.safe_load = custom_safe_load
sys.modules['yaml'] = mock_yaml

# For watchdog, we need FileSystemEventHandler to be a real class so we can inherit from it
class DummyFileSystemEventHandler:
    pass

mock_watchdog_events = MagicMock()
mock_watchdog_events.FileSystemEventHandler = DummyFileSystemEventHandler
sys.modules['watchdog'] = MagicMock()
sys.modules['watchdog.observers'] = MagicMock()
sys.modules['watchdog.events'] = mock_watchdog_events
