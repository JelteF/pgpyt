# Maintaining

This repo packages the pytest framework proposed for PostgreSQL on
pgsql-hackers as a single PyPI distribution, `pgpyt`. It contains two import
packages: `pgpyt` (fixtures and helpers for starting and driving servers) and
`libpq` (ctypes bindings). The bindings aren't a separate distribution because
PyPI doesn't allow a project named `libpq`.

## Updating

The code lives in the PostgreSQL tree under `src/test/pytest`. Don't edit
`src/` or `GUIDE.txt` here: change them there and re-sync.

```sh
./sync.py ~/work/postgres --ref <branch-or-commit>
```

This copies the files from that commit and records it in `SYNCED_FROM`.

## Testing

```sh
uv venv && uv pip install -e .
PG_CONFIG=/path/to/pg_config .venv/bin/pytest
```

## Releasing

Bump `version` in `pyproject.toml`, commit, then push a `v<version>` tag. The
publish workflow builds the package and uploads it with PyPI trusted
publishing. A version can only be uploaded once, even if it's deleted later.
