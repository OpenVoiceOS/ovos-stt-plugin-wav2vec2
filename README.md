# OVOS Wav2Vec2 STT
<!-- agent-hint
covers: install, mycroft.conf configuration and one Python example of the Wav2Vec2 STT plugin
source: pyproject.toml, ovos_stt_plugin_wav2vec/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) speech-to-text (STT) plugin transcribes speech with a [Wav2Vec2](https://ai.meta.com/blog/wav2vec-20-learning-the-structure-of-speech-from-raw-audio/) model from Hugging Face.
The model runs on your machine.
The plugin selects a default model for the language, or loads the model that you set.

## Install

The package name is `ovos-stt-plugin-wav2vec`, without the final `2` of the repository name.

```bash
uv pip install ovos-stt-plugin-wav2vec torchcodec
```

Run this command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

The plugin reads audio with `torchaudio`.
`torchaudio` 2.9 and later need TorchCodec for that, and the package does not list TorchCodec as a dependency.
TorchCodec decodes audio with the FFmpeg libraries of the system, so install FFmpeg too.
See the [TorchCodec installation instructions](https://github.com/pytorch/torchcodec#installing-torchcodec).

## Configuration

Set the plugin in `mycroft.conf`:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-wav2vec",
    "ovos-stt-plugin-wav2vec": {
      "use_cuda": false
    }
  }
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `model` | not set | A Hugging Face model id or a local directory. It replaces the default model of the language. |
| `lang` | the `lang` of the `stt` section, then the global `lang` | Selects the default model. It is also the language of a request that names none. |
| `use_cuda` | not set | `true` runs the model on a CUDA device. |

Without `model`, the plugin does not start for a language that has no default model.
A request in a language that has no default model fails, also with `model` set ([pull request #29](https://github.com/OpenVoiceOS/ovos-stt-plugin-wav2vec2/pull/29)).
Some codes differ from the standard tags, for example `jp` for Japanese and `cz` for Czech ([pull request #29](https://github.com/OpenVoiceOS/ovos-stt-plugin-wav2vec2/pull/29)).
[Models and languages](docs/models.md) lists the codes.

## Example

```python
from ovos_plugin_manager.utils.audio import AudioFile
from ovos_stt_plugin_wav2vec import Wav2VecSTT

stt = Wav2VecSTT({"lang": "pt-PT"})

with AudioFile("speech.wav") as source:
    audio = source.read()

print(stt.execute(audio))
```

The first run downloads the model from Hugging Face.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Models and languages](docs/models.md) | How the plugin selects a model, and the default model of each language code |
| [Use from Python](docs/python.md) | The methods of `Wav2VecSTT`, and the errors that they raise |
| [OVOS technical manual: STT plugin reference](https://openvoiceos.github.io/beta-technical-manual/stt-plugins-reference/) | This plugin with the other STT plugins of OpenVoiceOS |

## Related projects

- [OpenVoiceOS/ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager) loads and configures STT plugins for OVOS.

## Credits

[TigreGotico](https://tigregotico.pt) built this plugin for OpenVoiceOS under the [ILENIA](https://proyectoilenia.es) project.

<img src="img.png" width="128"/>

> The Ministerio para la Transformación Digital y de la Función Pública and the Plan de Recuperación, Transformación y Resiliencia funded this plugin. Funded by EU, NextGenerationEU, within the framework of the project [ILENIA](https://proyectoilenia.es), reference 2022/TL22/00215337.

<img src="img_1.png" width="64"/>

> O [Proxecto Nós](https://github.com/proxectonos) é un proxecto da Xunta de Galicia. A súa execución foi encomendada á Universidade de Santiago de Compostela, a través de dúas entidades de investigación en intelixencia artificial e tecnoloxías da linguaxe: o ILG (Instituto da Lingua Galega) e o CiTIUS (Centro Singular de Investigación en Tecnoloxías Intelixentes).

## License

The plugin has the [Apache License 2.0](LICENSE).
Each model has its own license. Read the model card before you use a model.
