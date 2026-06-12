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

class MockKeyBERT:
    def extract_keywords(self, *args, **kwargs):
        return [("mocked_keyword", 0.99)]

sys.modules['keybert'] = MagicMock()
sys.modules['keybert'].KeyBERT = MagicMock(return_value=MockKeyBERT())

sys.modules['sentence_transformers'] = MagicMock()
sys.modules['torch'] = MagicMock()
sys.modules['transformers'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['whisper'] = MagicMock()
sys.modules['magic'] = MagicMock()

# Watchdog mocks
watchdog = MagicMock()
watchdog_events = MagicMock()
watchdog_events.FileSystemEventHandler = MockFileSystemEventHandler
sys.modules['watchdog'] = watchdog
sys.modules['watchdog.events'] = watchdog_events
sys.modules['watchdog.observers'] = MagicMock()

# YAML mock
yaml = MagicMock()

config_content = {
    'watch_directory': 'test_watch',
    'organized_directory': 'test_organized',
    'use_ai': False,
    'confidence_threshold': 0.5,
    'models': {
        'image_classifier': 'dummy.tflite',
        'sentence_encoder': 'dummy_encoder'
    },
    'categories': {
      'Documents': ["pdf", "docx", "doc", "txt", "odt", "rtf", "epub", "mobi"],
      'Spreadsheets': ["xlsx", "xls", "csv", "ods"],
      'Presentations': ["pptx", "ppt", "odp"],
      'Images': ["jpg", "jpeg", "png", "gif", "bmp", "svg", "webp", "heic"],
      'Videos': ["mp4", "avi", "mkv", "mov", "wmv", "flv", "webm"],
      'Audio': ["mp3", "wav", "flac", "aac", "ogg", "m4a", "wma"],
      'Archives': ["zip", "rar", "7z", "tar", "gz", "bz2", "xz"],
      'Code': ["py", "js", "java", "cpp", "c", "cs", "go", "rs", "rb", "php", "html", "css"]
    }
}

yaml.safe_load.return_value = config_content
sys.modules['yaml'] = yaml
