manual = {
    "Devoluciones": "Puedes devolver un producto sin usar en 30 días.",
    "Garantía": "Los productos tienen tres años de garantía.",
}
stock = {("flexo", "azul"): 2, ("flexo", "rojo"): 0}

def consultar(pregunta, producto=None):
    texto = pregunta.casefold()
    fuentes = {}
    registro = []
    if any(p in texto for p in ("devol", "devuel", "portes")):
        fuentes["Devoluciones"] = manual["Devoluciones"]
    if "garant" in texto:
        fuentes["Garantía"] = manual["Garantía"]
    for color in ("azul", "rojo"):
        if color in texto:
            if not producto:
                return {}, [], "¿De qué producto hablamos?"
            registro.append((producto, color))
            cantidad = stock.get((producto, color))
            if cantidad is not None:
                fuentes["Almacén"] = f"{producto} {color}, {cantidad} unidades"
    return fuentes, registro, ""

pregunta = "Compré un flexo hace 20 días y sigue sin usar. ¿Puedo devolverlo? ¿Queda en azul?"
if __name__ == "__main__":
    datos, llamadas, aviso = consultar(pregunta, "flexo")
    print(datos)
    print(llamadas)

# Salida:
# {'Devoluciones': 'Puedes devolver un producto sin usar en 30 días.', 'Almacén': 'flexo azul, 2 unidades'}
# [('flexo', 'azul')]
