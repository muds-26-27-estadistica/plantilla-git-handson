"""Marca las tiendas cuya venta media diaria supera un umbral."""
import csv
from collections import defaultdict
from pathlib import Path

DATOS = Path(__file__).parent / "datos_ejemplo.csv"

UMBRAL_ALERTA = 100


def leer_ventas(ruta):
    """Devuelve un diccionario tienda -> lista de ventas diarias."""
    ventas = defaultdict(list)
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            ventas[fila["tienda"]].append(float(fila["ventas"]))
    return ventas


def media(valores):
    return sum(valores) / len(valores)


def resumen(ventas):
    """Devuelve tienda -> venta media."""
    # TODO: calcular la media de cada tienda con la función media()
    return {}


def tiendas_en_alerta(medias, umbral):
    return sorted(t for t, m in medias.items() if m > umbral)


if __name__ == "__main__":
    medias = resumen(leer_ventas(DATOS))
    for tienda, m in sorted(medias.items()):
        print(f"{tienda}: {m:.1f}")
    print("En alerta:", ", ".join(tiendas_en_alerta(medias, UMBRAL_ALERTA)) or "ninguna")
