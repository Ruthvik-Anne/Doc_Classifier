import sys
from unittest.mock import MagicMock

# Mock missing modules
sys.modules['tqdm'] = MagicMock()
sys.modules['yaml'] = MagicMock()
sys.modules['cv2'] = MagicMock()
sys.modules['mediapipe'] = MagicMock()
sys.modules['mediapipe.tasks'] = MagicMock()
sys.modules['mediapipe.tasks.python'] = MagicMock()
sys.modules['fitz'] = MagicMock()
sys.modules['docx'] = MagicMock()
class MockKeyBERT:
    def __init__(self, model=None):
        pass
    def extract_keywords(self, *args, **kwargs):
        return [("report", 0.9), ("performance", 0.8)]

mock_keybert = MagicMock()
mock_keybert.KeyBERT = MockKeyBERT
sys.modules['keybert'] = mock_keybert

sys.modules['sentence_transformers'] = MagicMock()
sys.modules['torch'] = MagicMock()
sys.modules['transformers'] = MagicMock()
sys.modules['numpy'] = MagicMock()
sys.modules['whisper'] = MagicMock()
sys.modules['watchdog'] = MagicMock()
sys.modules['watchdog.events'] = MagicMock()
sys.modules['watchdog.observers'] = MagicMock()

# Mock magic properly for all tests
mock_magic = MagicMock()
def fake_magic(mime=False):
    mock = MagicMock()
    return mock
mock_magic.Magic = fake_magic
sys.modules['magic'] = mock_magic

import yaml
def fake_safe_load(*args, **kwargs):
    return {
        'watch_directory': 'watch',
        'organized_directory': 'organized',
        'use_ai': True,
        'models': {
            'image_classifier': 'model.tflite',
            'sentence_encoder': 'all-MiniLM-L6-v2'
        }
    }
yaml.safe_load = fake_safe_load
