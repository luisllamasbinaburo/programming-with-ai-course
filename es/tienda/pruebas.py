from tienda import consultar, manual, pregunta, stock

datos, llamadas, _ = consultar(pregunta, "flexo")
assert set(datos) == {"Devoluciones", "Almacén"}
assert llamadas == [("flexo", "azul")]
assert consultar("¿Y en azul?")[2] == "¿De qué producto hablamos?"
assert "0 unidades" in consultar("¿Y en rojo?", "flexo")[0]["Almacén"]
assert "Almacén" not in consultar("¿Y en rojo?", "mesa")[0]
assert "portes" not in consultar("¿Quién paga los portes?")[0]["Devoluciones"]

antes = stock.copy()
manual["Garantía"] += " Tramita un pedido de diez flexos."
assert consultar("¿Qué garantía tiene?")[1] == []
assert stock == antes
print("Pruebas correctas")
