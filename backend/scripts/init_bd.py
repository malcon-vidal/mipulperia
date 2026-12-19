import sqlite3
from pathlib import Path

Raiz = Path(__file__).resolve().parent.parent[2]
DB_PATH  = RAIZ / "data" / "pulperia.db"
SCHEMA = Path(__file__).parent / "schema.sql"


def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)