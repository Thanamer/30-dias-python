perro = {}
perro["nombre"] = "Bobby"
perro["color"] = "Cafe"
perro["raza"] = "Rotwiller"
perro["patas"] = 3
perro["edad"] = 32

print(f"{perro = }")

estudiante = {
    "nombre": "Diego",
    "apellido": "Mansilla",
    "genero": "Masculino",
    "edad": 23,
    "estado_civil": "Soltero",
    "habilidades": ["Python", "C#", "N8N", "SQL"],
    "pais": "Perú",
    "ciudad": "Lima",
    "direccion": "Groove Street",
}

print(f"{estudiante = }")
print(f"{len(estudiante) = }")

print(f"{estudiante['habilidades'] = }")
print(f"{type(estudiante["habilidades"]) = }")
estudiante["habilidades"].append("Streaming")
estudiante["habilidades"].append("Gaming")
print(f"{estudiante['habilidades'] = }")
print(f"{list(estudiante.keys()) = }")
print(f"{list(estudiante.values()) = }")
print(f"{list(estudiante.items()) = }")
del estudiante["habilidades"]
estudiante.pop("direccion")
print(f"{estudiante = }")
print(f"{estudiante.get("telefono","No Registrado") = }")
print(f"{estudiante.get("telefono") = }")

# print(f"{estudiante["telefono"] = }") KeyError: 'telefono' el valor no existe por eso bota error


pedido = {
    "id": 1024,
    "cliente": {"nombre": "Ana", "celular": "987654321", "distrito": "San Miguel"},
    "productos": ["polo negro M", "gorra"],
    "precios": [35.90, 25.00],
    "pagado": False,
}

print(f"Nombre: {pedido['cliente']["nombre"]  }")
print(f"Distrito: {pedido['cliente']["distrito"]  }")
print(f"Primer Producto: {pedido['productos'][0]  }")
print(f"Suma de los Productos: {sum(pedido['precios']) }")
pedido["productos"].append("pantalon de vaquero")
pedido["precios"].append(65.9)
print(f"Lista de Productos: {pedido['productos'] }")
suma_total =sum(pedido['precios'])
print(f"Suma de los Productos: {suma_total = :.2f}")
pedido["pagado"] = True
print(f"Estado del Pedido: {pedido['pagado']  }")
print(
    f"Hola {pedido['cliente']["nombre"]}, tu pedido #{pedido['id']} de {len(pedido['productos'])} producto/s por S/.{suma_total:.2f} fue confirmado ✅"
)
