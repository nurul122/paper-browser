import importlib
import inspect
import pkgutil
from pathlib import Path

import jurnal

# Vercel hanya bisa menulis ke /tmp
ASAL = Path(jurnal.__file__).resolve().parent.parent / ".data"
BARU = Path("/tmp/data")
BARU.mkdir(parents=True, exist_ok=True)


def pindah(nilai):
    if isinstance(nilai, (str, Path)) and str(nilai).startswith(str(ASAL)):
        hasil = BARU / Path(nilai).relative_to(ASAL)
        return str(hasil) if isinstance(nilai, str) else hasil
    return nilai


def ubah_bawaan(fungsi):
    if fungsi.__defaults__:
        fungsi.__defaults__ = tuple(pindah(n) for n in fungsi.__defaults__)
    if fungsi.__kwdefaults__:
        fungsi.__kwdefaults__ = {k: pindah(n) for k, n in fungsi.__kwdefaults__.items()}


for info in pkgutil.iter_modules(jurnal.__path__):
    modul = importlib.import_module(f"jurnal.{info.name}")
    for nama, objek in list(vars(modul).items()):
        if inspect.isfunction(objek):
            ubah_bawaan(objek)
        elif inspect.isclass(objek):
            for isi in vars(objek).values():
                if inspect.isfunction(isi):
                    ubah_bawaan(isi)
        elif isinstance(objek, (str, Path)):
            setattr(modul, nama, pindah(objek))

from web_jurnal import Penangan


class handler(Penangan):
    def _cari(self, p):
        p.update(maks="30", jurnal_maks="15", cadangan="0")
        super()._cari(p)
