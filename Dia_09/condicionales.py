edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("Usted puede sacar su brevete")
else:
    print(f"le faltan {18-edad} años para sacar su brevete")

edad2 = int(input("Ingrese mi edad: "))
if edad>edad2:
    print(f"Eres {edad-edad2} años mayor que yo")
elif edad==edad2:
    print("Tenemos la misma edad")
else:
    print(f"Eres {edad2-edad} años menor que yo")

nro1=float(input("Ingrese 1er número: "))
nro2=float(input("Ingrese 2do número: "))
if nro1>nro2:
    print("El Primero es mayor al Segundo")
elif nro1==nro2:
    print("Ambos son iguales")
else:
    print("El Primero es menor al Segundo")

nota = int(input("Ingrese nota: "))
if nota>=18 and nota<=20:
   print("Excelente")
elif nota>=14 and nota<=17:
    print("Bueno")
elif nota>=11 and nota<=13:
    print("Aprobado")
elif nota>=0 and nota<=10:
    print("Desaprobado")
else:
    print("Nota Invalida")

mes=str(input("Ingresar mes: ")).strip().lower()
if mes in ["diciembre", "enero", "febrero"]:
    print("Es Verano")
elif mes in ["marzo", "abril", "mayo"]:
    print("Es Otoño")
elif mes in ["junio","julio","agosto"]:
    print("Es Invierno")
elif mes in ["septiembre","octubre","noviembre"]:
    print("Es Primavera")
else:
    print("Mes inexistente")


frutas = ["plátano", "naranja", "mango", "limón"]

nuevafruta = str(input("Ingrese Nueva Fruta: ")).strip().lower()

if nuevafruta in frutas:
    print("Esa Fruta ya esta registrada")
else:
    frutas.append(nuevafruta)
    print(frutas)

persona = {
    "nombre": "Diego",
    "apellido": "Mansilla",
    "edad": 23,
    "pais": "Perú",
    "casado": False,
    "habilidades": ["Python", "HTML", "CSS", "n8n"],
}

if "habilidades" in persona:
    habilidades = persona["habilidades"]
    medio = len(habilidades) // 2
    print(f"Habilidad del medio: {habilidades[medio]}")

if "Python" in persona["habilidades"]:
    print("Python esta dentro de habilidades")

if "HTML" in persona["habilidades"] and "CSS" in persona["habilidades"] and "Python" in persona["habilidades"] and "n8n" in persona["habilidades"]:
    print("Desarrollador Full Stack + Automatización")
elif "HTML" in persona["habilidades"] and "CSS" in persona["habilidades"]:
    print("Desarrollador Front-end")
elif "Python" in persona["habilidades"] and "n8n" in persona["habilidades"]:
    print("Especialista en automatización")
else:
    print("Perfil en construcción")

if not persona["casado"] and persona["pais"] == "Perú":
    print("Diego Mansilla vive en Perú y es soltero.")

mensaje = input("Cliente: ").lower()

if "precio" in mensaje:
    print("el precio es de 35.9")
elif "horario" in mensaje:
    print("el horario de atencion es de 10:00 AM a 7:00 PM")
elif "envio" in mensaje or "envío" in mensaje or "delivery" in mensaje:
    print("tenemos un coste de envio adicional de 15 soles")
else:
    print("Disculpa, no entendí. Escribe precio, horario o envío.")