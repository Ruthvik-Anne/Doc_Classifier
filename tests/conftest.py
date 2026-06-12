import sys
from unittest.mock import MagicMock

# Mock dependencies
sys.modules['tqdm'] = MagicMock()

mock_yaml = MagicMock()
mock_yaml.safe_load.return_value = {
    'use_ai': True,
    'watch_directory': '.',
    'organized_directory': '.',
    'categories': {
        'Images': ['jpg', 'png'],
        'Documents': ['pdf', 'txt'],
        'Audio': ['mp3']
    }
}
sys.modules['yaml'] = mock_yaml

sys.modules['cv2'] = MagicMock()
sys.modules['mediapipe'] = MagicMock()
sys.modules['fitz'] = MagicMock()
sys.modules['docx'] = MagicMock()
sys.modules['keybert'] = MagicMock()
sys.modules['sentence_transformers'] = MagicMock()
sys.modules['torch'] = MagicMock()
sys.modules['transformers'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['whisper'] = MagicMock()
sys.modules['magic'] = MagicMock()
sys.modules['watchdog'] = MagicMock()

# Explicitly mock nested packages
sys.modules['mediapipe.tasks'] = MagicMock()
sys.modules['mediapipe.tasks.python'] = MagicMock()
sys.modules['watchdog.observers'] = MagicMock()
sys.modules['watchdog.events'] = MagicMock()
sys.modules['watchdog.events.FileSystemEventHandler'] = MagicMock
