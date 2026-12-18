"""Medición local de lectura y SHA-256. Python 3.8 o posterior."""
import argparse
import hashlib
import statistics
import tempfile
import time
from pathlib import Path

MIB = 1024 ** 2


def medir(ruta, con_huella):
    inicio = time.perf_counter()
    cpu = time.process_time()
    h = hashlib.sha256() if con_huella else None
    total = 0
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(MIB), b""):
            total += len(bloque)
            if h is not None:
                h.update(bloque)
    firma = h.hexdigest() if h is not None else None
    return time.perf_counter() - inicio, time.process_time() - cpu, total, firma


def ensayo(ruta, mib):
    bloque = bytes(range(256)) * 4096
    with ruta.open("wb") as f:
        for _ in range(mib):
            f.write(bloque)
    referencia = medir(ruta, True)[3]
    muestras = {False: [], True: []}
    for i in range(5):
        for modo in ((False, True) if i % 2 == 0 else (True, False)):
            real, cpu, total, firma = medir(ruta, modo)
            if total != mib * MIB or (modo and firma != referencia):
                raise ValueError("Lectura incompleta o huella inesperada")
            muestras[modo].append((real, cpu))
    tiempos = []
    for modo, pares in muestras.items():
        real, cpu = map(statistics.median, zip(*pares))
        tiempos.append(real)
        print(f"{mib} MiB | {'SHA-256' if modo else 'lectura'} | "
              f"real {real:.6f} s | CPU {cpu:.6f} s | {mib/real:.1f} MiB/s")
        print("  Pasadas (s):", " ".join(f"{p[0]:.6f}" for p in pares))
    print(f"Variación de tiempo real: {100*(tiempos[1]/tiempos[0]-1):+.2f} %")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mib", nargs="*", type=int, default=[8, 64])
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as carpeta:
        for cantidad in args.mib:
            if not 1 <= cantidad <= 512:
                parser.error("Elegid tamaños de 1 a 512 MiB.")
            ensayo(Path(carpeta) / "datos.bin", cantidad)
