t=" hola mundo mundialmente mundero y mundano "

print(t.upper())
print(t.lower())
print(t.title())
print(t.capitalize())
print(t.strip())
print(t.replace("hola", "adiós"))
print(t.split())
print(t.find("o"))
print("/".join(t))
print(t.count("u"))
print(t.startswith(" hola"))
print(t.endswith("mundano "))
print(t.isdigit())
print(t.isalpha())

nombre = input("Ingrese su nombre: ")
print(nombre.upper())

p1="treinta" 
p2="dias"
p3="de"
p4="python"

frase =" ".join([p1, p2, p3, p4])
print(frase) 

empresa="Coding For All"
print(len(empresa))
print(empresa.upper())
print(empresa.lower())
print(empresa.title())
print(empresa.swapcase())
print(empresa[:6])
print(empresa[0])
print(empresa[-1])

empresas="Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(empresas.split(", "))
siglas="Python For Everyone"
print("".join([siglas[0], siglas[7], siglas[11]]))
textto_espacios="           Coding For All      "
print(textto_espacios.strip())
lista=['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(" # ".join(lista))
frase2="No puedes terminar una frase con porque porque porque es una conjunción"
print(frase2.find("porque"))
print(frase2.rfind("porque"))
print(frase2.count("porque"))
print(empresa.startswith("Coding"))
print(empresa.endswith("coding"))

print("Nombre\tEdad\tPais\tCiudad\nDiego\t23\tPerú\tLima")
a = 8
b = 6
print(f"{a} + {b} = {a+b}")
print(f"{a} - {b} = {a-b}")
print(f"{a} * {b} = {a*b}")
print(f"{a} / {b} = {a/b:.2f}")
print(f"{a} % {b} = {a%b}")
print(f"{a} ** {b} = {a**b}")
print(f"{a} // {b} = {a//b}")

mensaje="     hola quiero 2 polos negros talla M    "
mensaje_limpio = mensaje.strip()
print(mensaje_limpio)
print("¿Pide polos?:","polo" in mensaje_limpio.lower())

#los strings son valores de texto sirve para guardar palabras,frases,parrafos (no son editables y siguen una secuencia de orden).