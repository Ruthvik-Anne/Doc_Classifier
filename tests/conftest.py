import sys
from unittest.mock import MagicMock

class MockFileSystemEventHandler:
    pass

sys.modules['tqdm'] = MagicMock()
sys.modules['cv2'] = MagicMock()
sys.modules['mediapipe'] = MagicMock()
sys.modules['mediapipe.tasks'] = MagicMock()
sys.modules['mediapipe.tasks.python'] = MagicMock()
sys.modules['fitz'] = MagicMock()
sys.modules['docx'] = MagicMock()
sys.modules['sentence_transformers'] = MagicMock()
sys.modules['torch'] = MagicMock()
sys.modules['transformers'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['whisper'] = MagicMock()
sys.modules['magic'] = MagicMock()
watchdog_mock = MagicMock()
watchdog_mock.events.FileSystemEventHandler = MockFileSystemEventHandler
sys.modules['watchdog'] = watchdog_mock
sys.modules['watchdog.events'] = watchdog_mock.events
sys.modules['watchdog.observers'] = MagicMock()

yaml_mock = MagicMock()
def mock_safe_load(stream):
    return {
        'watch_directory': '.',
        'organized_directory': 'Organized',
        'use_ai': True,
        'rules': {'categories': {}, 'extensions': {}}
    }
yaml_mock.safe_load = mock_safe_load
sys.modules['yaml'] = yaml_mock

keybert_mock = MagicMock()
keybert_model_mock = MagicMock()
keybert_model_mock.extract_keywords.return_value = [('keyword', 0.9)]
keybert_mock.KeyBERT.return_value = keybert_model_mock
sys.modules['keybert'] = keybert_mock
