"""Compara dos formas de hacer el mismo trabajo con la fórmula SCI (ISO/IEC 21031:2024): SCI = (E x I + M) / R

Uso:  python3 sci.py --vatios 30
      python3 sci.py --vatios 30 --intensidad 80 --clientes 4000

El trabajo: averiguar qué clientes de una lista están también en la lista de bajas.
R (unidad funcional) = 1 000 informes. Los vatios son los que mides con el enchufe medidor.
"""
import argparse
import time

M_EQUIPO = 215_000                 # g CO2e de fabricar un portátil
VIDA = 6 * 215 * 8 * 3600          # segundos de uso: 6 años x 215 días x 8 horas


def lento(clientes, bajas):
    return [c for c in clientes if c in bajas]          # recorre la lista entera cada vez


def rapido(clientes, bajas):
    conjunto = set(bajas)
    return [c for c in clientes if c in conjunto]       # búsqueda directa


def segundos(funcion, clientes, bajas):
    mejor = None
    for _ in range(3):
        t = time.perf_counter()
        funcion(clientes, bajas)
        d = time.perf_counter() - t
        mejor = d if mejor is None else min(mejor, d)
    return mejor


def main():
    p = argparse.ArgumentParser(description="SCI de dos algoritmos")
    p.add_argument("--vatios", type=float, required=True, help="potencia medida del equipo")
    p.add_argument("--intensidad", type=float, default=258, help="g CO2e por kWh de la red (258)")
    p.add_argument("--clientes", type=int, default=6000)
    a = p.parse_args()
    clientes = [f"cliente{i}" for i in range(a.clientes)]
    bajas = [f"cliente{i}" for i in range(1, 2 * a.clientes, 2)]
    assert lento(clientes[:50], bajas) == rapido(clientes[:50], bajas)
    print(f"{'Versión':<10}{'s por informe':>15}{'E (kWh)':>12}{'ExI (g)':>10}{'M (g)':>9}{'SCI (g/1000 informes)':>24}")
    for nombre, f in (("lista", lento), ("conjunto", rapido)):
        s = segundos(f, clientes, bajas)
        e = a.vatios * s * 1000 / 3_600_000             # 1 000 informes
        m = M_EQUIPO * s * 1000 / VIDA                  # parte de la fabricación que toca a este trabajo
        print(f"{nombre:<10}{s:>15.5f}{e:>12.6f}{e * a.intensidad:>10.3f}{m:>9.3f}{e * a.intensidad + m:>24.3f}")


if __name__ == "__main__":
    main()
