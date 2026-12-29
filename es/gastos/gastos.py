import csv
import sys
from collections import defaultdict

CATEGORIAS = {"supermercado": "Comida", "gasolinera": "Coche"}

def a_centimos(texto):
    """'-1.012,40' -> -101240"""
    entero, _, decimales = texto.replace(".", "").partition(",")
    return int(entero + decimales.ljust(2, "0"))

def categoria(concepto):
    for palabra, nombre in CATEGORIAS.items():
        if palabra in concepto.lower():
            return nombre
    return "Sin clasificar"

def resumen(filas):
    total = defaultdict(int)
    for fila in filas:
        importe = a_centimos(fila["importe"])
        if importe < 0:
            total[categoria(fila["concepto"])] -= importe
    return dict(total)

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8", newline="") as archivo:
        gastos = resumen(csv.DictReader(archivo, delimiter=";"))
    for nombre, centimos in sorted(gastos.items(), key=lambda g: -g[1]):
        print(f"{nombre:<16}{centimos / 100:>10.2f} €")
