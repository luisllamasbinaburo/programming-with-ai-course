import pytest
from gastos import a_centimos, categoria, resumen

@pytest.mark.parametrize("texto, esperado", [
    ("-54,30", -5430),
    ("1.850,00", 185000),
    ("-1.012,40", -101240),
    ("-54", -5400),
    ("-54,3", -5430),
    ("-0,50", -50),
])
def test_a_centimos(texto, esperado):
    assert a_centimos(texto) == esperado

def test_categoria_ignora_mayusculas():
    assert categoria("SUPERMERCADO LA PLAZA") == categoria("Supermercado La Plaza") == "Comida"

def test_los_ingresos_no_cuentan():
    assert resumen([{"concepto": "NOMINA", "importe": "1.850,00"}]) == {}

def test_resumen_de_gastos():
    filas = [
        {"concepto": "NOMINA", "importe": "1.850,00"},
        {"concepto": "SUPERMERCADO", "importe": "-54,30"},
        {"concepto": "Supermercado", "importe": "-1.012,40"},
        {"concepto": "CINE CENTRO", "importe": "-17,80"},
    ]
    assert resumen(filas) == {"Comida": 106670, "Sin clasificar": 1780}
