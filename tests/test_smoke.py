"""
Checks that the packaged code works outside the PostgreSQL tree: that the
fixtures load, find the installation through pg_config alone, and can run a
server. The framework's real tests live in the PostgreSQL tree.
"""

import contextlib

import libpq
from pgpyt.paths import BINDIR, LIBDIR


def test_query(pg):
    assert pg.sql("SELECT 1 + 1") == 2


def test_config_rollback(pg):
    pg.append_conf(work_mem="64MB")
    pg.reload()
    assert pg.sql("SHOW work_mem") == "64MB"


def test_config_was_rolled_back(pg):
    assert pg.sql("SHOW work_mem") != "64MB"


def test_two_servers(create_pg):
    a = create_pg()
    b = create_pg()
    assert a.port != b.port
    assert a.sql("SELECT 1") == b.sql("SELECT 1")


def test_bare_libpq(pg):
    handle = libpq.load_libpq_handle(BINDIR, LIBDIR)
    with contextlib.ExitStack() as stack:
        conn = libpq.connect(
            handle, stack, host=pg.host, port=pg.port, dbname="postgres"
        )
        assert conn.sql("SELECT 42") == 42
