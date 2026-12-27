empresas = {"Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"}
print(f"{empresas = }")
A = {19, 22, 24, 20, 25, 26}
print(f"{A = }")
B = {19, 22, 20, 25, 26, 24, 28, 27}
print(f"{B = }")
edades = [22, 19, 24, 25, 26, 24, 25, 24]
print(f"{edades = }")

print(f"{len(empresas) = }")
empresas.add("Twitter")
print(f"{empresas = }")
empresas.update(["Nvidia","Gaijin","Chevron","AMD"])
print(f"{empresas = }")
empresas.remove("Gaijin")
print(f"{empresas = }")
empresas.discard("Linux") # no da error si es que el valor no existe
# empresas.remove("Linux") da error y detiene el programa por que el elemento deberia de estar no puede ser un valor inexistente "KeyError: 'Linux'"


print(f"{A.union(B) = }")
print(f"{A.intersection(B) = }")
print(f"{A.issubset(B) = }")
print(f"{A.isdisjoint(B) = }")
print(f"{A.symmetric_difference(B) = }")
print(f"{A - B = }")
print(f"{B - A = }")

edades_set = set(edades)
print(f"{len(edades) = }")
print(f"{len(edades_set) = }")

frase = "Soy profesor y me encanta inspirar y enseñar a la gente y me encanta aprender"
print(frase)
palabras = frase.lower().split(" ")
print(palabras)
palabras_unicas = set(palabras)
print("¿Cuántas palabras únicas tiene esta frase? =", len(palabras_unicas))


clientes_whatsapp = ["Ana", "Luis", "Carla", "Ana", "Pedro"]
clientes_whatsapp_set = set(clientes_whatsapp)
clientes_instagram = ["Luis", "María", "Pedro", "Sofía"]
clientes_instagram_set = set(clientes_instagram)
clientes_unicos = clientes_whatsapp + clientes_instagram
clientes_unicos = set(clientes_unicos)
print("¿Cuántos clientes únicos hay en total, contando los dos canales?")
print(f"{len(clientes_unicos) = }")
print("¿Quiénes escribieron por los dos canales?")
print(f"{clientes_instagram_set.intersection(clientes_whatsapp_set) = }")
print("¿Quiénes solo escribieron por WhatsApp?")
print(f"{clientes_whatsapp_set.difference(clientes_instagram_set) = }")
# los sets al igual que las listas y tuplas son conjuntos de datos pero sin un orden en especifico,no permiten repetidos y son modificables (vease como conjuntos matematicos todos dentro de un circulo en ves de en una lista con un orden)