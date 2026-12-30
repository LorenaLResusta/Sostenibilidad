"""Mide el peso de una web guardada en una carpeta y estima sus emisiones.

Uso:  python3 peso.py web-pesada
      python3 peso.py web-ligera --visitas 20000

La columna «transferido» comprime con gzip los ficheros de texto, como hace un servidor bien configurado.
La estimación usa 0,5 kWh por GB: es solo un orden de magnitud y sirve para comparar dos versiones, no como dato exacto.
"""
import argparse
import gzip
import sys
from pathlib import Path

TEXTO = {".html", ".css", ".js", ".svg", ".json", ".txt", ".xml"}
KWH_POR_GB = 0.5
KG_POR_KWH = 0.258


def main():
    p = argparse.ArgumentParser(description="Peso y emisiones estimadas de una web")
    p.add_argument("carpeta", type=Path)
    p.add_argument("--visitas", type=int, default=10000, help="visitas al mes (10000)")
    a = p.parse_args()
    ficheros = [f for f in sorted(a.carpeta.rglob("*")) if f.is_file()]
    if not ficheros:
        sys.exit(f"No hay ficheros en {a.carpeta}")
    total = 0
    print(f"{'Fichero':<28}{'En disco':>12}{'Transferido':>14}")
    for f in ficheros:
        datos = f.read_bytes()
        enviado = len(gzip.compress(datos)) if f.suffix.lower() in TEXTO else len(datos)
        total += enviado
        print(f"{str(f.relative_to(a.carpeta)):<28}{len(datos) / 1000:>9.1f} kB{enviado / 1000:>11.1f} kB")
    gb = total * a.visitas / 1e9
    print(f"\nPeso por visita: {total / 1000:.1f} kB")
    print(f"{a.visitas} visitas al mes: {gb:.2f} GB, unos {gb * KWH_POR_GB * KG_POR_KWH:.2f} kg CO2e al mes")


if __name__ == "__main__":
    main()
