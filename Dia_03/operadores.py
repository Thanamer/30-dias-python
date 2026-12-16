edad_usuario = 23
altura_usuario = 1.72
nro_complejo = 4 + 3j
print(edad_usuario)
print(altura_usuario)
print(nro_complejo)
print(type(nro_complejo))


base=float(input("Ingrese la base del triángulo: "))
altura=float(input("Ingrese la altura del triángulo: "))
lado1=float(input("Ingrese el lado 1 del triángulo: "))
lado2=float(input("Ingrese el lado 2 del triángulo: "))
lado3=float(input("Ingrese el lado 3 del triángulo: "))
perimetro = lado1 + lado2 + lado3
area_triangulo = (base * altura) / 2
print("El área del triángulo es:", area_triangulo)
print("El perímetro del triángulo es:", perimetro)

largo = float(input("Ingrese el largo del rectángulo: "))
ancho = float(input("Ingrese el ancho del rectángulo: "))
area_rectangulo = largo * ancho
perimetro_rectangulo = 2 * (largo + ancho)
print("El área del rectángulo es:", area_rectangulo)
print("El perímetro del rectángulo es:", perimetro_rectangulo)

pagoxhora=28
horas_trabajadas=float(input("Ingrese el número de horas trabajadas: "))
salario=pagoxhora*horas_trabajadas
print("El salario del empleado es:", salario)


print("¿Python y Dragon tienen la misma longitud? :", len("python") == len("dragon"))
print("¿'on' está en 'python' y 'dragon'? :", "on" in "python"and "on" in "dragon")
frase = "Espero que este curso no tenga mucho jargon"
print("¿'jargon' está en la frase? :", "jargon" in frase) 
numero=int(input("Ingrese un número par: "))
print(numero % 2 == 0)
print(7//3 == int(2.7))
print(type("10") == type(10))

print("La edad del usuario en segundos es:", edad_usuario*365*24*60*60)
for n in range(1, 6):
    print(f"{n} {n**0} {n**1} {n**2} {n**3}")
