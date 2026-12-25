# Models and languages
<!-- agent-hint
covers: model selection, the default model of each language code, the language check, decoding
source: ovos_stt_plugin_wav2vec/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: python.md
-->

This page says how the plugin selects a model, and lists the default model of each language code.
Read it before you set `lang` or `model`.

## How the plugin selects a model

The plugin selects the model once, when it starts.

1. If `model` is set, the plugin loads that model.
2. If `model` is not set, the plugin takes the part of `lang` before the first `-`. For `pt-BR`, that part is `pt`. It loads the default model of that code.
3. If the code has no default model, the plugin raises `ValueError`.

A later request in another language uses the same model.

The value of `model` goes to `Wav2Vec2Processor.from_pretrained` and `Wav2Vec2ForCTC.from_pretrained`.
Give a Wav2Vec2 CTC model, as a Hugging Face model id or a local directory.
You can [search Hugging Face for Wav2Vec2 models](https://huggingface.co/models?pipeline_tag=automatic-speech-recognition&sort=likes&search=%2Fwav2vec2).

## The language of a request

Each request to `execute` has a language.
The plugin takes the part before the first `-` and looks for it in the codes of the tables below.
If the code is not there, the request raises `ValueError`, also when `model` is set.

So `model` changes the model of a listed language. It does not add a language.
For a model of another language, call [`transcribe_file`](python.md#transcribe-a-file) from Python.
This limit is tracked in [pull request #29](https://github.com/OpenVoiceOS/ovos-stt-plugin-wav2vec2/pull/29).

## Codes that differ from the standard tags

| Code in the table | Standard tag | What happens |
| :--- | :--- | :--- |
| `jp` | `ja` (Japanese) | Set `lang` to `jp`. A request in `ja-JP` still raises `ValueError`. |
| `cz` | `cs` (Czech) | Set `lang` to `cz`. A request in `cs-CZ` still raises `ValueError`. |
| `hk` | `zh-HK` (Hong Kong) | With `lang` set to `zh-HK`, the plugin loads the `zh` model. Set `lang` to `hk` for the Hong Kong model. |
| `rm-sursilv` | `rm-sursilv` (Romansh, Sursilvan) | No value of `lang` selects this model, because the plugin reads only `rm`. |
| `rm-vallader` | `rm-vallader` (Romansh, Vallader) | No value of `lang` selects this model, because the plugin reads only `rm`. |

To use a Romansh model, set `model` to its id and call [`transcribe_file`](python.md#transcribe-a-file).
These limits are tracked in [pull request #29](https://github.com/OpenVoiceOS/ovos-stt-plugin-wav2vec2/pull/29) (codes) and [issue #30](https://github.com/OpenVoiceOS/ovos-stt-plugin-wav2vec2/issues/30) (Romansh).

## Default models

The first table gives regional tags, and the code that each one resolves to.

| Language tag | Code | Default model |
| :--- | :--- | :--- |
| `pt-PT` | `pt` | `jonatasgrosman/wav2vec2-xls-r-1b-portuguese` |
| `pt-BR` | `pt` | `jonatasgrosman/wav2vec2-xls-r-1b-portuguese` |
| `es-CO` | `es` | `facebook/wav2vec2-large-xlsr-53-spanish` |
| `fr-FR` | `fr` | `facebook/wav2vec2-large-xlsr-53-french` |
| `it-IT` | `it` | `facebook/wav2vec2-large-xlsr-53-italian` |
| `de-DE` | `de` | `facebook/wav2vec2-large-xlsr-53-german` |
| `nl-NL` | `nl` | `facebook/wav2vec2-large-xlsr-53-dutch` |
| `da-DK` | `da` | `vachonni/wav2vec2-large-xls-r-300m-dansk-CV-80` |
| `kab` | none | not supported |
| `hi-IN` | `hi` | `infinitejoy/wav2vec2-large-xls-r-300m-hindi` |
| `bn-IN` | `bn` | `arijitx/wav2vec2-large-xlsr-bengali` |
| `mwr` | none | not supported |

The other codes follow in code order.

| Code | Default model |
| :--- | :--- |
| `ab` | `infinitejoy/wav2vec2-large-xls-r-300m-abkhaz` |
| `ar` | `jonatasgrosman/wav2vec2-large-xlsr-53-arabic` |
| `as` | `infinitejoy/wav2vec2-large-xls-r-300m-assamese` |
| `ba` | `infinitejoy/wav2vec2-large-xls-r-300m-bashkir` |
| `bas` | `infinitejoy/wav2vec2-large-xls-r-300m-basaa` |
| `bg` | `infinitejoy/wav2vec2-large-xls-r-300m-bulgarian` |
| `br` | `infinitejoy/wav2vec2-large-xls-r-300m-breton` |
| `ca` | `PereLluis13/wav2vec2-xls-r-1b-ca-lm` |
| `cnh` | `infinitejoy/wav2vec2-large-xls-r-300m-hakha-chin` |
| `cv` | `infinitejoy/wav2vec2-large-xls-r-300m-chuvash` |
| `cy` | `infinitejoy/wav2vec2-large-xls-r-300m-welsh` |
| `cz` | `arampacha/wav2vec2-large-xlsr-czech` |
| `el` | `jonatasgrosman/wav2vec2-large-xlsr-53-greek` |
| `en` | `jonatasgrosman/wav2vec2-xls-r-1b-english` |
| `eo` | `cpierse/wav2vec2-large-xlsr-53-esperanto` |
| `fa` | `jonatasgrosman/wav2vec2-large-xlsr-53-persian` |
| `fi` | `GetmanY1/wav2vec2-large-fi-lp-cont-pt-1500h` |
| `ga` | `infinitejoy/wav2vec2-large-xls-r-300m-irish` |
| `gl` | `proxectonos/Nos_ASR-wav2vec2-large-xlsr-53-gl-with-lm` |
| `gn` | `infinitejoy/wav2vec2-large-xls-r-300m-guarani` |
| `ha` | `infinitejoy/wav2vec2-large-xls-r-300m-hausa` |
| `he` | `imvladikon/wav2vec2-large-xlsr-53-hebrew` |
| `hk` | `voidful/wav2vec2-large-xlsr-53-hk` |
| `hu` | `jonatasgrosman/wav2vec2-large-xlsr-53-hungarian` |
| `hy` | `infinitejoy/wav2vec2-large-xls-r-300m-armenian` |
| `ia` | `infinitejoy/wav2vec2-large-xls-r-300m-interlingua` |
| `id` | `indonesian-nlp/wav2vec2-large-xlsr-indonesian` |
| `jp` | `jonatasgrosman/wav2vec2-large-xlsr-53-japanese` |
| `jv` | `indonesian-nlp/wav2vec2-indonesian-javanese-sundanese` |
| `ka` | `infinitejoy/wav2vec2-large-xls-r-300m-georgian` |
| `ko` | `kresnik/wav2vec2-large-xlsr-korean` |
| `ku` | `infinitejoy/wav2vec2-large-xls-r-300m-kurdish` |
| `ky` | `infinitejoy/wav2vec2-large-xls-r-300m-kyrgyz` |
| `lb` | `Lemswasabi/wav2vec2-large-xlsr-53-842h-luxembourgish-14h-with-lm` |
| `lg` | `indonesian-nlp/wav2vec2-luganda` |
| `lt` | `infinitejoy/wav2vec2-large-xls-r-300m-lithuanian` |
| `ml` | `Bluecast/wav2vec2-Malayalam` |
| `mn` | `infinitejoy/wav2vec2-large-xls-r-300m-mongolian` |
| `mr` | `infinitejoy/wav2vec2-large-xls-r-300m-marathi-cv8` |
| `mt` | `infinitejoy/wav2vec2-large-xls-r-300m-maltese` |
| `ne` | `gagan3012/wav2vec2-xlsr-nepali` |
| `or` | `infinitejoy/wav2vec2-large-xls-r-300m-odia` |
| `pa` | `kingabzpro/wav2vec2-large-xlsr-53-punjabi` |
| `pl` | `facebook/wav2vec2-large-xlsr-53-polish` |
| `rm-sursilv` | `infinitejoy/wav2vec2-large-xls-r-300m-romansh-sursilvan` |
| `rm-vallader` | `infinitejoy/wav2vec2-large-xls-r-300m-romansh-vallader` |
| `ro` | `infinitejoy/wav2vec2-large-xls-r-300m-romanian` |
| `ru` | `jonatasgrosman/wav2vec2-large-xlsr-53-russian` |
| `sah` | `infinitejoy/wav2vec2-large-xls-r-300m-sakha` |
| `sk` | `infinitejoy/wav2vec2-large-xls-r-300m-slovak` |
| `sl` | `infinitejoy/wav2vec2-large-xls-r-300m-slovenian` |
| `su` | `indonesian-nlp/wav2vec2-indonesian-javanese-sundanese` |
| `sv` | `KBLab/wav2vec2-large-voxpopuli-sv-swedish` |
| `sw` | `alokmatta/wav2vec2-large-xlsr-53-sw` |
| `ta` | `infinitejoy/wav2vec2-large-xls-r-300m-tamil-cv8` |
| `te` | `anuragshas/wav2vec2-large-xlsr-53-telugu` |
| `tr` | `mpoyraz/wav2vec2-xls-r-300m-cv7-turkish` |
| `tt` | `infinitejoy/wav2vec2-large-xls-r-300m-tatar` |
| `uk` | `arampacha/wav2vec2-large-xlsr-ukrainian` |
| `ur` | `infinitejoy/wav2vec2-large-xls-r-300m-urdu` |
| `vi` | `nguyenvulebinh/wav2vec2-base-vietnamese-250h` |
| `zh` | `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn` |

## Decoding

- The plugin resamples the audio to 16 kHz when the file has another rate.
- For each frame it takes the most probable token (greedy CTC decoding).
- It uses no language model, also for a model whose id ends in `lm`.

---
[Home](index.md) · [Next →](python.md)
