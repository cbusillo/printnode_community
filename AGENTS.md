# AGENTS.md

## What PrintNode Community does

PrintNode Community is a community-maintained Python client for the PrintNode remote-printing API.
It lets Python programs call PrintNode's printing services; it is not an official PrintNode release.
Evidence: [README.md](README.md).

## Project Mission

Prioritize correctness, compatibility, clear releases, and a learning-friendly development workflow.

## Direction

Follow the Director's [overall direction](https://github.com/cbusillo/direction/blob/HEAD/DIRECTION.md),
which takes precedence over repository instructions.

## Branch and PR Rules

- The default branch is `main`.
- Keep repo workflow defaults in `.github/github.json` so future
  GitHub workflow sessions can discover non-secret repo workflow facts,
  validation commands, GitHub signal availability, docs routing, important
  workflows, and cleanup policy.
- Follow the shared [GitHub workflow](https://github.com/cbusillo/codex-skills/blob/main/skills/github/SKILL.md).
- Keep pull requests small enough to review.
- Treat default-branch migration and repository settings as explicit maintenance tasks.

## Python Project Standards

- Use `pyproject.toml` as the project source of truth.
- Use `uv` for local development, dependency locking, testing, and builds.
- Keep `uv.lock` committed for reproducible development and CI.
- Preserve the `printnode_community` import path unless a breaking-change pull request explicitly changes it.
- Prefer modern Python packaging practices while avoiding unnecessary rewrites.
- Write Python and Odoo JavaScript in the shared
  [Python and Odoo style](https://github.com/cbusillo/codex-skills/blob/HEAD/skills/references/python-odoo-style.md).
- This library's supported Python range in `pyproject.toml` and public API
  compatibility take precedence over Odoo runtime targets and newer typing features.

## Dependency Maintenance

- Renovate updates dependencies through `renovate.json`, which extends the shared preset.
- Renovate pull requests must pass the same CI as human pull requests.

## Testing Standards

- The default test suite must not require real PrintNode credentials.
- Use mocked HTTP tests for normal CI.
- Gate live PrintNode API tests behind explicit environment variables.
- Add or update tests for behavior changes.
- Do not remove coverage just because legacy tests are awkward.
- Follow the shared [Tests rules](https://github.com/cbusillo/codex-skills/blob/HEAD/instructions/global.md#tests).

## Release Standards

- `publish.yml` releases every `main` commit whose CI passed and whose installed contents differ from PyPI's latest; `scripts/pypi_release_decision.py` picks the level from the code. Do not bump the version in `pyproject.toml`.
- A change that alters behavior without changing the public API, and any deliberate minor or major release, needs a manual `publish.yml` run with the version.
- PyPI's trusted publisher is bound to the workflow file name `publish.yml`, with any environment; keep that name.
- Preserve `printnode_community` as the import package.

## Local Verification

Use the canonical gates from `.github/github.json`:

```sh
uv sync --locked
uv build
uv run twine check dist/*
```

For tests, follow the [local/CI command contract](https://github.com/cbusillo/codex-skills/blob/HEAD/skills/github/references/config-schema.md#workflow-metadata).
Replace `{test_paths}` in `test.local` with a nonempty selection of affected
test paths. Select complete safety modules by the changed authentication flow
or mutating endpoint and its callers. Release packaging verification keeps its existing
build checks; its full-suite coverage comes from CI and Publish.

If a command cannot be run locally, mention why in the pull request body.
