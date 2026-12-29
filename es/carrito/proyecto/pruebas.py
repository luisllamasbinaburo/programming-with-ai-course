# proyecto/pruebas.py
from carrito import total

resultado = total([10, 5])
assert resultado == 15, f"carrito.total([10, 5]) devuelve {resultado}, se esperaba 15"
print("Pruebas correctas")
