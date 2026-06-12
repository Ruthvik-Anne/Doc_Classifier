import sys
from unittest.mock import MagicMock
import pytest

# Mock magic properly
mock_magic = MagicMock()
# MagicMock returns the same MagicMock for magic.Magic() calls, so we should make sure we return different mocks
def fake_magic(mime=False):
    mock = MagicMock()
    return mock
mock_magic.Magic = fake_magic

sys.modules['magic'] = mock_magic

from pathlib import Path
from smart_organizer.file_detector import FileDetector

def test_file_detector_init():
    fd = FileDetector()
    assert fd.mime_detector is not None
    assert fd.desc_detector is not None

def test_file_detector_detect_success():
    fd = FileDetector()

    # Configure the mock
    fd.mime_detector.from_file.return_value = "image/jpeg"
    fd.desc_detector.from_file.return_value = "JPEG image data"

    file_path = Path("test.jpg")
    result = fd.detect(file_path)

    assert result["mime_type"] == "image/jpeg"
    assert result["description"] == "JPEG image data"
    assert result["extension"] == "jpg"

def test_file_detector_detect_exception():
    fd = FileDetector()

    # Configure the mock to raise an exception
    fd.mime_detector.from_file.side_effect = Exception("File read error")

    file_path = Path("test.txt")
    result = fd.detect(file_path)

    assert result["mime_type"] == "application/octet-stream"
    assert result["description"] == "Error: File read error"
    assert result["extension"] == "txt"

def test_is_image():
    fd = FileDetector()
    assert fd.is_image("image/png") is True
    assert fd.is_image("image/jpeg") is True
    assert fd.is_image("application/pdf") is False

def test_is_video():
    fd = FileDetector()
    assert fd.is_video("video/mp4") is True
    assert fd.is_video("video/x-matroska") is True
    assert fd.is_video("image/png") is False

def test_is_audio():
    fd = FileDetector()
    assert fd.is_audio("audio/mpeg") is True
    assert fd.is_audio("audio/wav") is True
    assert fd.is_audio("video/mp4") is False

def test_is_document():
    fd = FileDetector()
    assert fd.is_document("application/pdf") is True
    assert fd.is_document("application/vnd.openxmlformats-officedocument.wordprocessingml.document") is True
    assert fd.is_document("text/plain") is True
    assert fd.is_document("image/jpeg") is False
