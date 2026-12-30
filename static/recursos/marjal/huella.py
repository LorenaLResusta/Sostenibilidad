"""Calcula la huella de carbono de una organización a partir de dos CSV.

Uso:  python3 huella.py
      python3 huella.py --plantilla 24
      python3 huella.py --cambio "Electricidad=-20" --cambio "Gas natural=-100"

--cambio aplica un porcentaje a todas las filas de una fuente: sirve para simular medidas de mejora.
"""
import argparse
import csv
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def leer(nombre):
    with open(AQUI / nombre, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def calcular(consumos, factores, cambios):
    filas = []
    for n, c in enumerate(consumos, start=2):
        fuente = c["fuente"]
        if fuente not in factores:
            sys.exit(f"consumos.csv, línea {n}: la fuente «{fuente}» no está en factores.csv")
        cantidad = float(c["cantidad"]) * (1 + cambios.get(fuente, 0) / 100)
        filas.append((int(c["alcance"]), c["concepto"], cantidad * factores[fuente]))
    return filas


def leer_cambios(textos, factores):
    cambios = {}
    for t in textos:
        fuente, _, pct = t.partition("=")
        if fuente not in factores:
            sys.exit(f"--cambio: la fuente «{fuente}» no existe. Fuentes: {', '.join(factores)}")
        try:
            cambios[fuente] = float(pct)
        except ValueError:
            sys.exit(f"--cambio: escribe un porcentaje, por ejemplo \"{fuente}=-20\"")
        if cambios[fuente] < -100:
            sys.exit("--cambio: no se puede reducir más de un 100 %")
    return cambios


def main():
    p = argparse.ArgumentParser(description="Huella de carbono por alcances")
    p.add_argument("--plantilla", type=int, help="número de personas, para el dato por persona")
    p.add_argument("--cambio", action="append", default=[], metavar="FUENTE=PORCENTAJE")
    a = p.parse_args()
    factores = {f["fuente"]: float(f["kgco2e_por_unidad"]) for f in leer("factores.csv")}
    filas = calcular(leer("consumos.csv"), factores, leer_cambios(a.cambio, factores))
    total = sum(kg for _, _, kg in filas)
    for alcance in sorted({x[0] for x in filas}):
        propias = [x for x in filas if x[0] == alcance]
        print(f"\nAlcance {alcance}: {sum(x[2] for x in propias) / 1000:.2f} t CO2e")
        for _, concepto, kg in sorted(propias, key=lambda x: -x[2]):
            print(f"  {concepto:<52}{kg:>10.0f} kg {100 * kg / total:>5.1f} %")
    a12 = sum(x[2] for x in filas if x[0] < 3)
    print(f"\nAlcances 1 y 2: {a12 / 1000:.2f} t CO2e")
    print(f"Total con el alcance 3 calculado: {total / 1000:.2f} t CO2e")
    if a.plantilla:
        print(f"Por persona (alcances 1 y 2): {a12 / a.plantilla:.0f} kg CO2e")


if __name__ == "__main__":
    main()
