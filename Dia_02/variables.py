import math

nombre = "diego"
apellido = "mansilla"
nombre_completo = nombre + " " + apellido
pais = "Perú"
ciudad = "Lima"
edad = 23
año = 2026
es_casado = False
es_verdadero = True
luz_encendida = True

juego_favorito, precio, nro_de_bugs = "Cyberpunk 2077", 60.5, 1000

print("Nombre:", type(nombre))
print("Apellido:", type(apellido))
print("Nombre completo:", type(nombre_completo))
print("País:", type(pais))
print("Ciudad:", type(ciudad))
print("Edad:", type(edad))
print("Año:", type(año))
print("Es casado:", type(es_casado))
print("Es verdadero:", type(es_verdadero))
print("Luz encendida:", type(luz_encendida))
print("Juego favorito:", type(juego_favorito))
print("Precio:", type(precio))
print("Número de bugs:", type(nro_de_bugs))

print("Nro de Letras del nombre:", len(nombre))
print("Nro de Letras del apellido:", len(apellido))
print("¿El nombre es más largo?",len(nombre) > len(apellido))
print("¿El nombre es más corto?",len(nombre) < len(apellido))


num_uno, num_dos = 5, 4
total = num_uno + num_dos
diferencia = num_uno - num_dos
producto = num_uno * num_dos
division = num_uno / num_dos
residuo = num_uno % num_dos
potencia = num_uno ** num_dos
division_entera = num_uno // num_dos

print("Numeros: ",num_uno,"y",num_dos)
print("Suma:", total)
print("Diferencia:", diferencia)
print("Producto:", producto)
print("Division:", division)
print("Residuo:", residuo)
print("Potencia:", potencia)
print("Division entera:", division_entera)

radio = 30
area = math.pi * radio ** 2
circunferencia = 2 * math.pi * radio
print("Área del círculo:", area)
print("Circunferencia del círculo:", circunferencia)
radio_usuario = float(input("Ingresa el radio del círculo: "))
print("Pi:", math.pi)
area_usuario = math.pi * radio_usuario ** 2
circunferencia_usuario = 2 * math.pi * radio_usuario
print("Área del círculo con radio", radio_usuario, "es:", area_usuario)
print("Circunferencia del círculo con radio", radio_usuario, "es:", circunferencia_usuario)


nombre_usuario = input("Ingresa tu nombre: ")
apellido_usuario = input("Ingresa tu apellido: ")
pais_usuario = input("Ingresa tu país: ")
edad_usuario = int(input("Ingresa tu edad: "))
print(f"Hola {nombre_usuario} {apellido_usuario}, tienes {edad_usuario} años y eres de {pais_usuario}.")