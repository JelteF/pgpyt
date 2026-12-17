# pgpyt

A pytest framework for tests that start and drive real PostgreSQL servers:
initdb, start/stop, editing `postgresql.conf` and `pg_hba.conf` with automatic
rollback between tests, multiple servers per test, and connections through
bundled ctypes bindings for libpq.

**Unofficial.** This is extracted from a patch proposed on pgsql-hackers that
adds a pytest framework to PostgreSQL itself. The API will change while that
patch is reviewed. If it's accepted, this package is meant to move to the
PostgreSQL project.

## Usage

The server under test is found through `pg_config`, from the `PG_CONFIG`
environment variable or `PATH`.

Load the fixtures in your `pyproject.toml` (they're not loaded automatically,
because importing them changes the process's environment and locale):

```toml
[tool.pytest.ini_options]
addopts = ["-p", "pgpyt.fixtures"]
# Optional: fail tests on WARNINGs from the server.
filterwarnings = ["error::libpq.PostgresWarning"]
```

Then:

```python
def test_simple_query(pg):
    assert pg.sql("SELECT 1 + 1") == 2


def test_config_change(pg):
    pg.append_conf(work_mem="64MB")
    pg.reload()
    assert pg.sql("SHOW work_mem") == "64MB"
    # Restored automatically after the test.


def test_two_servers(create_pg):
    primary = create_pg("primary")
    other = create_pg("other")
```

Main fixtures: `pg`, `conn`, `connect`, `create_pg`, `create_pg_module`.

## Documentation

The full guide is [GUIDE.txt](https://github.com/JelteF/pgpyt/blob/main/GUIDE.txt),
which is the README of the framework in the PostgreSQL tree. Its "Running the
tests" and "Directory structure" sections are about running tests inside
PostgreSQL itself. The rest, from "Writing tests" onwards, applies here too.

## The libpq bindings

The package also installs `libpq`, thin ctypes bindings for PostgreSQL's
client library. Unlike a general purpose driver they stay close to the C API,
which makes them useful for testing PostgreSQL's own behaviour: protocol
features, error fields, notices, pipelining. For applications, use
[psycopg](https://www.psycopg.org/) instead.

They contain no compiled code: libpq is loaded from an existing PostgreSQL
installation. Outside the fixtures, pass the directories `pg_config` reports:

```python
import contextlib
import subprocess

import libpq

bindir = subprocess.check_output(["pg_config", "--bindir"], text=True).strip()
libdir = subprocess.check_output(["pg_config", "--libdir"], text=True).strip()
handle = libpq.load_libpq_handle(bindir, libdir)

with contextlib.ExitStack() as stack:
    conn = libpq.connect(handle, stack, host="localhost", dbname="postgres")
    print(conn.sql("SELECT version()"))
```

## Versions

The framework is developed against PostgreSQL's master branch. It may use
server features or settings that older releases don't have. The bindings need
libpq from PostgreSQL 17 or later.

## License

PostgreSQL License, see LICENSE.
