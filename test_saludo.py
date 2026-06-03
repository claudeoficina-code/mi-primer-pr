from unittest.mock import patch
from datetime import date
from saludo import saludo


def test_saludo_contiene_nombre():
    resultado = saludo("Ana")
    assert "Ana" in resultado


def test_saludo_formato():
    with patch("saludo.date") as mock_date:
        mock_date.today.return_value = date(2026, 6, 2)
        resultado = saludo("Luis")
    assert resultado == "¡Hola, Luis! Hoy es lunes 2 de junio de 2026."
