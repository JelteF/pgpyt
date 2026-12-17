# pgpyt

A pytest framework for tests that start and drive real PostgreSQL servers:
initdb, start/stop, editing `postgresql.conf` and `pg_hba.conf` with automatic
rollback between tests, multiple servers per test, and connections through the
[`libpq`](https://pypi.org/project/libpq/) bindings.

**Unofficial.** This is extracted from a patch proposed on pgsql-hackers that
adds a pytest framework to PostgreSQL itself. The API will change while that
patch is reviewed. If it's accepted, this package
is meant to move to the PostgreSQL project.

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

The full guide is [GUIDE.txt](https://github.com/JelteF/pgpyt/blob/main/pgpyt/GUIDE.txt),
which is the README of the framework in the PostgreSQL tree. Its "Running the
tests" and "Directory structure" sections are about running tests inside
PostgreSQL itself. The rest, from "Writing tests" onwards, applies here too.

## Versions

The framework is developed against PostgreSQL's master branch. It may use
server features or settings that older releases don't have.

## License

PostgreSQL License, see LICENSE.
