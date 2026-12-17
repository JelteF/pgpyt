# libpq

Thin ctypes bindings for PostgreSQL's libpq client library. Unlike a general
purpose driver, they stay close to the C API, which makes them useful for
testing PostgreSQL's own behaviour: protocol features, error fields, notices,
pipelining.

**Unofficial.** This is extracted from a patch proposed on pgsql-hackers that
adds a pytest framework to PostgreSQL itself. The API will change while that
patch is reviewed. If it's accepted, this package is meant to move to the
PostgreSQL project.

This is not a replacement for [psycopg](https://www.psycopg.org/); use that
for applications.

## Usage

The package contains no compiled code: it loads `libpq` from an existing
PostgreSQL installation, so you pass the directories `pg_config` reports.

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

For tests, the [`pgpyt`](https://pypi.org/project/pgpyt/) package
wraps this up in pytest fixtures.

## License

PostgreSQL License, see LICENSE.
