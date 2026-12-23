# Use from Python
<!-- agent-hint
covers: the constructor, the methods of Wav2VecSTT and the errors they raise
source: ovos_stt_plugin_wav2vec/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: models.md
-->

This page shows how to call `Wav2VecSTT` without a voice assistant.
Install the package first, as the [README](../README.md#install) says.

## Create the engine

```python
from ovos_stt_plugin_wav2vec import Wav2VecSTT

stt = Wav2VecSTT({"lang": "gl"})
```

The argument is a dictionary with the keys `model`, `lang` and `use_cuda`.
The constructor does not read the plugin section of `mycroft.conf`, so pass each key that you need.
Without `lang`, the engine uses the language of the OVOS session.
The constructor loads the model.

## Transcribe audio data

```python
from ovos_plugin_manager.utils.audio import AudioFile
from ovos_stt_plugin_wav2vec import Wav2VecSTT

stt = Wav2VecSTT({"lang": "gl"})

with AudioFile("speech.wav") as source:
    audio = source.read()

text = stt.execute(audio, language="gl-ES")
results = stt.transcribe(audio, lang="gl-ES")
```

`execute` returns the text as a string.
`transcribe` returns a list with one `(text, 1.0)` pair. The plugin gives no confidence score, so the value is always `1.0`.

Without a language argument, each method uses the `lang` of the engine.
The argument goes through the [language check](models.md#the-language-of-a-request).
It does not change the model.
Write the tag with `-`, and write the code in lower case.

The plugin is not a streaming engine. Give it the audio of a complete utterance.

## Transcribe a file

```python
from ovos_stt_plugin_wav2vec import Wav2VecSTT

stt = Wav2VecSTT({"model": "path/to/your/model"})
print(stt.transcribe_file("speech.wav"))
```

`transcribe_file` reads the file with `torchaudio`, resamples it to 16 kHz and returns the text.
It has no language check, so it works with a model of a language that has no default model.
Give it a mono file, because the method returns one transcript only.

## List the codes

```python
from ovos_stt_plugin_wav2vec import Wav2VecSTT

stt = Wav2VecSTT({"lang": "gl"})
print(sorted(stt.available_languages))
```

`available_languages` holds the codes of the [default models](models.md#default-models).

## Errors

| Error | When | What to do |
| :--- | :--- | :--- |
| `ValueError` from the constructor | `model` is not set, and the code of `lang` has no default model | Use a listed code, or set `model` |
| `ValueError` from `execute` or `transcribe` | The code of the request has no default model | Use a listed code |
| `ImportError` that names TorchCodec | `torchaudio` 2.9 or later reads a file, and TorchCodec is not installed | Install `torchcodec`, see the [README](../README.md#install) |

---
[← Prev](models.md) · [Home](index.md)
