# pgpyt

PyPI packaging for the pytest framework proposed for PostgreSQL on
pgsql-hackers. Two packages, released together:

- [`libpq/`](libpq/): ctypes bindings for libpq.
- [`pgpyt/`](pgpyt/): pytest fixtures and helpers for starting and
  driving PostgreSQL servers.

Unofficial, and meant to move to the PostgreSQL project if the patch is
accepted.

## Updating

The code lives in the PostgreSQL tree under `src/test/pytest`. Don't edit
`*/src/` here: change it there and re-sync.

```sh
./sync.py ~/work/postgres --ref <branch-or-commit>
```

This copies the files from that commit and records it in `SYNCED_FROM`.

## Testing

```sh
uv venv && uv pip install -e libpq -e pgpyt
PG_CONFIG=/path/to/pg_config .venv/bin/pytest tests
```

## Releasing

Bump `version` in both `pyproject.toml` files (and the `libpq` pin in
`pgpyt`), commit, then push a `v<version>` tag. The publish workflow
builds both packages and uploads them with PyPI trusted publishing.
