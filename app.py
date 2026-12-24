from pathlib import Path

from jurnal.katalog import Katalog

# Vercel hanya bisa menulis ke /tmp
Katalog.__init__.__defaults__ = (
    Path("/tmp/katalog.sqlite3"),
    Katalog.__init__.__defaults__[1],
)

from web_jurnal import Penangan


class handler(Penangan):
    pass
