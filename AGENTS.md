# AGENTS.md

`ovos-stt-plugin-wav2vec2` is an OpenVoiceOS STT plugin that transcribes speech with Wav2Vec2 CTC models.
The package name and the entry point are `ovos-stt-plugin-wav2vec`, without the final `2`.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_stt_plugin_wav2vec/__init__.py` | The `Wav2VecSTT` class and the `LANG2MODEL` table |
| `ovos_stt_plugin_wav2vec/version.py` | The version block |
| `pyproject.toml` | Dependencies and the `opm.stt` entry point |
| `README.md`, `docs/` | Documentation |
| `docs/check_examples.py` | Compares the documentation with the code |
| `.github/workflows/` | CI and release workflows |

## Setup

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e . torchcodec
```

## Checks

The repository has no tests.

| Command | Workflow |
| :--- | :--- |
| `uv build`, then install the wheel | `build_tests.yml` |
| `uv build`, install the wheel, then check that OPM finds the plugin | `opm-check.yml` |
| `ruff check . --exclude _gh_automations` (a finding does not fail the job) | `lint.yml` |
| `actionlint -shellcheck= -pyflakes=` (a finding fails the job) | `lint.yml` |

`license_check.yml`, `pip_audit.yml`, `repo-health.yml` and `release-preview.yml` run shared jobs from `OpenVoiceOS/gh-automations`.

Run the documentation check after a change to the code or the documentation. No workflow runs it.

```bash
python3 docs/check_examples.py
```

## Rules

- Open a pull request against `dev`.
- A merge to `dev` publishes an alpha release (`release_workflow.yml`), except when the pull request changes only documentation. A push to `master` publishes a stable release (`publish_stable.yml`).
- Documentation in that rule means the Markdown files in the root (not `CHANGELOG.md`), and the Markdown files and pictures in `docs/`. `docs/check_examples.py` is not documentation. The source is `scripts/docs_only.py` of `OpenVoiceOS/gh-automations`.
- The release workflows write `version.py`. Do not edit it, and keep the `START_VERSION_BLOCK` and `END_VERSION_BLOCK` lines.
- `LANG2MODEL` keys are compared with the part of a language tag before the first `-`. A key that contains `-` matches no request.
- A change to `LANG2MODEL` needs the same change in the tables of `docs/models.md`. Keep the number of codes in `docs/index.md` correct. `README.md` names `jp` and `cz` as examples, so change it when one of those keys changes.
- A change to a config key needs the same change in `README.md` and in the pages of `docs/`. The documentation check does not compare the key list in `docs/python.md`.
