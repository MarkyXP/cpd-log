import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Generator

_db = sqlite3.connect("database.db")


@contextmanager
def _get_db():
    try:
        cur = _db.cursor()
        yield cur
    finally:
        _db.commit()
        cur.close()


@contextmanager
def _get_query(filename: str):
    with open(f"app/db/{filename}.sql", "r") as f:
        yield f.read()


@dataclass
class Log:
    id: int = 0
    category_id: int = 0
    activity_id: int = 0
    description: str = ""
    attachments: str = ""


def _create_tables():
    with _get_db() as _db:
        with _get_query("logs_create") as query:
            _db.execute(query)


def get_log_count():
    with _get_db() as _db:
        with _get_query("logs_get_count") as query:
            _db.execute(query)
            count = _db.fetchone()[0]
    return count


def add_log(category_id: int, activity_id: int, description: str, attachments: str):
    with _get_db() as _db:
        with _get_query("log_create") as query:
            _db.execute(query, (category_id, activity_id, description, attachments))
        with _get_query("get_last_id") as query:
            _db.execute(query)
            last_id = _db.fetchone()[0]
    return last_id


def get_log(id: int) -> Log:
    try:
        with _get_db() as _db:
            with _get_query("log_get") as query:
                _db.execute(query, (id))
                log = _db.fetchone()
        return Log(**log)
    except Exception as _:
        return Log()


_create_tables()
