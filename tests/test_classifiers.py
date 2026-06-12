from pathlib import Path
from smart_organizer.config import Config
from smart_organizer.classifiers import ImageClassifier, DocumentClassifier


def test_config_loads():
    cfg = Config()
    assert cfg.get('use_ai') is not None


def test_image_classifier_model_path_missing(tmp_path, monkeypatch):
    cfg = Config()

    # Override model path to a non-existent file
    original_get = cfg.get
    def mock_get(k, default=None):
        if k == 'models.image_classifier':
            return 'missing_model.tflite'
        return original_get(k, default)

    monkeypatch.setattr(cfg, 'get', mock_get)

    clf = ImageClassifier(cfg)
    try:
        clf.load_model()
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        assert True


def test_document_classifier_basic(monkeypatch, tmp_path):
    cfg = Config()

    # Reduce model to a small one to avoid heavy downloads in CI
    original_get = cfg.get
    def mock_get(k, default=None):
        if k == 'models.sentence_encoder':
            return 'all-MiniLM-L6-v2'
        return original_get(k, default)

    monkeypatch.setattr(cfg, 'get', mock_get)

    clf = DocumentClassifier(cfg)

    # Mock extract_keywords so we don't need real KeyBERT
    monkeypatch.setattr(clf, 'extract_text', lambda *args: 'This is a test document about finance')

    # Mock keybert extraction returning valid format [(keyword, score)]
    class MockKwModel:
        def extract_keywords(self, *args, **kwargs):
            return [('finance', 0.95)]
    clf.kw_model = MockKwModel()
    clf.model_loaded = True

    # Create a small text file
    text_file = tmp_path / 'sample.txt'
    text_file.write_text('This is a short report about quarterly performance and financial results.')

    result = clf.classify(text_file, mime_type='text/plain')
    assert 'label' in result
    assert 'confidence' in result
