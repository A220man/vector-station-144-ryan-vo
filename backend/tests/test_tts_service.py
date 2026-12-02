import pytest
from unittest.mock import patch, MagicMock
from app.tts import TTSService


def test_tts_service_instantiation():
    """Test that TTSService can be instantiated with default config."""
    svc = TTSService()
    assert svc is not None
    assert svc.is_loaded() is False
    assert svc.model_dir is not None


def test_tts_service_is_loaded_default():
    """Test that is_loaded() returns False when no model is loaded."""
    svc = TTSService()
    assert svc.is_loaded() is False


def test_tts_service_load_model_marks_loaded():
    """Test that load_model sets the internal TTS instance and marks as loaded."""
    svc = TTSService()
    with patch("app.tts.CoquiTTS") as mock_tts_class:
        mock_instance = MagicMock()
        mock_tts_class.return_value = mock_instance
        svc.load_model("tts_models/en/ljspeech/tacotron2-DDC")
        assert svc.is_loaded() is True
        assert svc._tts is mock_instance
        assert svc._model_name == "tts_models/en/ljspeech/tacotron2-DDC"


def test_tts_service_synthesize_without_model():
    """Test that synthesize raises RuntimeError when no model loaded."""
    svc = TTSService()
    with pytest.raises(RuntimeError, match="No model loaded"):
        svc.synthesize("test text")
