# Ejercicio 1: Operadores aritmeticos y tipos de datos

print(3 + 4) # suma
print(3 - 4) # resta
print(3 * 4) # multiplicacion
print(3 / 4) # division
print(3 % 4) # modulo 3 entre 4 cabe 0 veces y sobran 3
print(3 ** 4) # exponente
print(3 // 4) # division entera

print("Diego")
print("Mansilla")
print("Peru")
print("Estoy aprendiendo Python")
print(type(10)) # tipo de dato entero
print(type(9.8)) # tipo de dato flotante
print(type(3.14)) # tipo de dato flotante
print(type(4-4j)) # tipo de dato complejo
print(type(['Diego', 'Python', 'Perú'])) # tipo de dato lista
print(type(('Diego', 'Python', 'Perú'))) # tipo de dato tupla
print(type("diego")) # tipo de dato string
print(type({"nombre": "Diego", "apellido": "Mansilla"})) # tipo de dato diccionario
print(type({"Diego", "Python", "Perú"})) # tipo de dato conjunto
print(type(True)) # tipo de dato booleano
print(type({"rojo", "azul"})) # tipo de dato set

# Ejercicio 2: 

x1, y1 = 2, 3
x2, y2 = 10, 8

print(((x2 - x1)**2 + (y2 - y1)**2)**0.5) # distancia entre dos puntos