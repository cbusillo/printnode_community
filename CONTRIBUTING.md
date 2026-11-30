# Contributing

Thank you for helping maintain this PrintNode API client. This fork aims to be careful, compatible, and easy to learn from.

## Workflow

Follow [repository direction](AGENTS.md#direction) and [Branch and PR Rules](AGENTS.md#branch-and-pr-rules).

- Include tests for behavior changes.
- Update documentation when user-facing behavior changes.
- Mention any command you could not run in the pull request body.

## Development

The project uses `pyproject.toml` and `uv`. Use the validation gates recorded
in `.github/github.json`:

```sh
uv sync --locked
uv build
uv run twine check dist/*
```

Select local tests under [Local Verification](AGENTS.md#local-verification).

## Tests

Follow [Testing Standards](AGENTS.md#testing-standards).

## Compatibility

Preserve the `printnode_community` import path. Say so in the pull request when a
change breaks compatibility.

## Releases

Merges to `main` release automatically; see [Releases](README.md#releases).
