"""Busca las horas con menos emisiones para lanzar una tarea que puede esperar.

Uso:  python3 cuando.py --horas 3 --kwh 6
Lee intensidad_dia.csv (curva de ejemplo de un día soleado; cámbiala por la de hoy).
"""
import argparse
import csv
import sys
from pathlib import Path

p = argparse.ArgumentParser(description="Mejor franja del día para una tarea")
p.add_argument("--horas", type=int, required=True, help="duración de la tarea en horas enteras")
p.add_argument("--kwh", type=float, required=True, help="energía total de la tarea")
a = p.parse_args()
with open(Path(__file__).resolve().parent / "intensidad_dia.csv", encoding="utf-8", newline="") as f:
    g = [float(x["gco2e_kwh"]) for x in csv.DictReader(f)]
if not 1 <= a.horas <= len(g):
    sys.exit(f"--horas tiene que estar entre 1 y {len(g)}")
franjas = [(sum(g[h:h + a.horas]) / a.horas, h) for h in range(len(g) - a.horas + 1)]
for texto, (media, h) in (("Mejor franja", min(franjas)), ("Peor franja", max(franjas))):
    print(f"{texto}: de {h}:00 a {h + a.horas}:00 · media {media:.0f} g/kWh · {media * a.kwh:.0f} g CO2e")
