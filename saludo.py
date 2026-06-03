import argparse
from datetime import date

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]


def saludo(nombre: str) -> str:
    hoy = date.today()
    dia_semana = DIAS[hoy.weekday()]
    mes = MESES[hoy.month - 1]
    return f"¡Hola, {nombre}! Hoy es {dia_semana} {hoy.day} de {mes} de {hoy.year}."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Saluda al usuario.")
    parser.add_argument("--nombre", required=True, help="Tu nombre")
    args = parser.parse_args()
    print(saludo(args.nombre))
