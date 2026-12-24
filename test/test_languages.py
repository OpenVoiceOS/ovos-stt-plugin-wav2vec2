"""Choice of the model for a language. No model is downloaded."""
from unittest.mock import patch

import pytest
from ovos_plugin_manager.utils.audio import AudioData

from ovos_stt_plugin_wav2vec import Wav2VecSTT

AUDIO = AudioData(b"\x00\x00" * 1600, 16000, 2)


@pytest.fixture
def loaded():
    """Names of the models that the plugin loads."""
    names = []
    with patch("ovos_stt_plugin_wav2vec.Wav2Vec2Processor.from_pretrained"), \
            patch("ovos_stt_plugin_wav2vec.Wav2Vec2ForCTC.from_pretrained", side_effect=names.append), \
            patch.object(Wav2VecSTT, "transcribe_file", return_value="text"):
        yield names


@pytest.mark.parametrize("lang,model", [
    ("ja-JP", "jonatasgrosman/wav2vec2-large-xlsr-53-japanese"),
    ("cs-CZ", "arampacha/wav2vec2-large-xlsr-czech"),
    ("yue-HK", "voidful/wav2vec2-large-xlsr-53-hk"),
    ("pt-PT", "jonatasgrosman/wav2vec2-xls-r-1b-portuguese"),
    ("jp", "jonatasgrosman/wav2vec2-large-xlsr-53-japanese"),
    ("cz", "arampacha/wav2vec2-large-xlsr-czech"),
    ("hk", "voidful/wav2vec2-large-xlsr-53-hk"),
])
def test_default_model(loaded, lang, model):
    stt = Wav2VecSTT({"lang": lang})
    assert loaded == [model]
    assert stt.execute(AUDIO) == "text"
    assert stt.execute(AUDIO, language=lang) == "text"


def test_available_languages_are_language_codes():
    langs = Wav2VecSTT.available_languages
    assert {"ja", "cs", "yue"} <= langs
    assert not {"jp", "cz", "hk"} & langs


def test_configured_model_takes_any_language(loaded):
    stt = Wav2VecSTT({"lang": "eu-ES", "model": "someone/wav2vec2-basque"})
    assert loaded == ["someone/wav2vec2-basque"]
    assert stt.execute(AUDIO) == "text"
    assert stt.execute(AUDIO, language="eu-ES") == "text"


def test_language_without_a_model_is_refused(loaded):
    with pytest.raises(ValueError):
        Wav2VecSTT({"lang": "eu-ES"})
    stt = Wav2VecSTT({"lang": "pt-PT"})
    with pytest.raises(ValueError):
        stt.execute(AUDIO, language="eu-ES")
