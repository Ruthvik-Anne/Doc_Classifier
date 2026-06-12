import sys
from unittest.mock import MagicMock

class MockModule(MagicMock):
    pass

class MockYaml(MagicMock):
    def safe_load(self, f):
        return {
            'watch_directory': 'path/to/watch/directory',
            'organized_directory': 'path/to/organized/directory',
            'use_ai': True,
            'categories': {
                'Documents': ['pdf', 'docx', 'txt'],
                'Images': ['jpg', 'jpeg', 'png', 'gif'],
                'Videos': ['mp4', 'mkv', 'avi'],
                'Audio': ['mp3', 'wav', 'flac']
            }
        }

sys.modules['tqdm'] = MockModule()
sys.modules['cv2'] = MockModule()
sys.modules['mediapipe'] = MockModule()
sys.modules['mediapipe.tasks'] = MockModule()
sys.modules['mediapipe.tasks.python'] = MockModule()
sys.modules['fitz'] = MockModule()
sys.modules['docx'] = MockModule()
sys.modules['keybert'] = MockModule()
sys.modules['sentence_transformers'] = MockModule()
sys.modules['torch'] = MockModule()
sys.modules['transformers'] = MockModule()
sys.modules['numpy'] = MockModule()
sys.modules['whisper'] = MockModule()
sys.modules['magic'] = MockModule()
sys.modules['watchdog'] = MockModule()

class DummyFileSystemEventHandler:
    pass

mock_events = MockModule()
mock_events.FileSystemEventHandler = DummyFileSystemEventHandler
sys.modules['watchdog.events'] = mock_events

sys.modules['watchdog.observers'] = MockModule()
sys.modules['yaml'] = MockYaml()
