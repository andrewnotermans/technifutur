import sqlite3
from contextlib import closing

DB_PATH = "file:/home/st1807-11/technifutur/02_sql/netflix-db/netflixdb.sqlite?mode=ro"
with closing(sqlite3.connect(DB_PATH, uri=True)) as conn:
    rows = conn.execute("SELECT COUNT(*) FROM movie").fetchone()
    print("Nombre de films : ", rows[0])
