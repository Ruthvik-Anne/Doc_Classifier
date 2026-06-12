import sys
from unittest.mock import MagicMock

# Mock out missing dependencies to avoid ModuleNotFoundError
sys.modules['tqdm'] = MagicMock()
sys.modules['cv2'] = MagicMock()
sys.modules['mediapipe'] = MagicMock()
sys.modules['mediapipe.tasks'] = MagicMock()
sys.modules['mediapipe.tasks.python'] = MagicMock()
sys.modules['fitz'] = MagicMock()
sys.modules['docx'] = MagicMock()
sys.modules['keybert'] = MagicMock()
sys.modules['sentence_transformers'] = MagicMock()
sys.modules['torch'] = MagicMock()
sys.modules['transformers'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['whisper'] = MagicMock()
sys.modules['magic'] = MagicMock()
sys.modules['yaml'] = MagicMock()

# Mock yaml.safe_load for Config testing
import yaml
yaml.safe_load = MagicMock(return_value={
    'watch_directory': 'test_watch',
    'organized_directory': 'test_organized',
    'use_ai': True,
    'watcher': {
        'ignore_patterns': [],
        'debounce_seconds': 2
    }
})

# Mock watchdog
sys.modules['watchdog'] = MagicMock()
sys.modules['watchdog.observers'] = MagicMock()
sys.modules['watchdog.events'] = MagicMock()

# Important: Watchdog FileSystemEventHandler must be a real class, not a MagicMock
# otherwise super().__init__ or inheritance checks might fail
class DummyEventHandler:
    pass
sys.modules['watchdog.events'].FileSystemEventHandler = DummyEventHandler
