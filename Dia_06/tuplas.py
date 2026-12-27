primeratupla = ()

hermanos = ("Jose Luis", "Jorge Luis", "Luis Enrique")
print(hermanos)
hermanas = ("Mayela", "Malena")
print(hermanas)
familia_hermanos = hermanos + hermanas
print(familia_hermanos)
print(len(familia_hermanos))
padres = ("Cristina", "Manuel", "Teolinda")
miembros_familia = familia_hermanos + padres
print(miembros_familia)


a, *resto = miembros_familia
print(a)
print(resto)
frutas = ("manzana", "pera", "banana")
verduras = ("pepino", "berenjena", "brocoli")
productos_animales = ("pollo", "pescado", "bistec")
comida_tupla = frutas + verduras + productos_animales
print(comida_tupla)
comida_lista = list(comida_tupla)
comida_lista.append("chocolate")
print(comida_lista)
print("Medio:", comida_tupla[len(comida_tupla) // 2])
comida_lista.pop(len(comida_lista) // 2)
print(comida_lista)
print(comida_lista[0:3])
print(comida_lista[-3:])

paises_nordicos = ("Dinamarca", "Finlandia", "Islandia", "Noruega", "Suecia")
print("Estonia" in paises_nordicos)
print("Islandia" in paises_nordicos)

solo = "python"
solo2 = ("python",)
print(type(solo))
print(type(solo2))


TALLAS = ("S", "M", "L", "XL")

ingreso = input("Ingrese Talla:")
ingreso = ingreso.upper()
ingreso = ingreso.strip()
print("¿La talla esta dentro de las que tenemos?:", ingreso in TALLAS)

# frutas[0]="kiwi" → TypeError: las tuplas no se pueden modificar



# las tuplas a diferencia de las listas no son editables si no que son un conjunto de valores ya preestablecidos y fijos (cuentan con un orden y permiten valores repetidos).