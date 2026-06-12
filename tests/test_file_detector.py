from pathlib import Path
from smart_organizer.file_detector import FileDetector

def test_file_detector_success(tmp_path):
    detector = FileDetector()
    file_path = tmp_path / "test.txt"
    file_path.write_text("Hello, world!")

    result = detector.detect(file_path)
    assert result["mime_type"] == "text/plain"
    assert "description" in result
    assert result["extension"] == "txt"

def test_file_detector_error(monkeypatch, tmp_path):
    detector = FileDetector()
    file_path = tmp_path / "test.error.log"
    file_path.write_text("Some error data")

    def mock_raise(*args, **kwargs):
        raise Exception("Mocked magic error")

    monkeypatch.setattr(detector.mime_detector, "from_file", mock_raise)

    result = detector.detect(file_path)
    assert result["mime_type"] == "application/octet-stream"
    assert result["description"] == "Error: Mocked magic error"
    assert result["extension"] == "log"
