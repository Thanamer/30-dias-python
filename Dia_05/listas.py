vacio = []
lleno = [1, 2, 3, 4, 5]
mis_datos = ["Diego", 23, 1.72, "Soltero","San Miguel"]
empresas = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
print(len(empresas))
print(empresas[0])
print(empresas[len(empresas)//2])
print(empresas[-1])
empresas[4] = "Nvidia"
print(empresas)
empresas.append("Tesla")
empresas.insert(4, "Intel")
print(empresas)
empresas[1]=empresas[1].upper()
print(empresas)
print(" # ".join(empresas))
print("¿Esta Google?","Google" in empresas)
print(sorted(empresas))
empresas.sort()
print(empresas)
empresas.sort(reverse=True)
print(empresas)
print(empresas[0:3])
print(empresas[-3:])
empresas.pop()
empresas.pop(0)
empresas.pop(len(empresas)//2)
print(empresas)



edades = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
edades.sort()
print(edades)
print(sum(edades)/len(edades))
print(max(edades) - min(edades))
mitad=len(edades)//2
mediana= (edades[mitad-1]+edades[mitad])/2
print("mediana:",mediana)



front_end = ["HTML", "CSS", "JS", "React", "Redux"]
back_end = ["Node", "Express", "MongoDB"]
full_stack = front_end + back_end
print(full_stack)
full_stack.insert(full_stack.index("Redux")+1,"Python")
full_stack.insert(full_stack.index("Redux")+1,"SQL")
print(full_stack)
paises=["China", "Rusia", "USA", "Finlandia", "Suecia", "Noruega", "Dinamarca"]
pais1,pais2,pais3,*escandinavos = paises
print(pais1)
print(pais2)
print(pais3)
print(" ".join(escandinavos))


pedido = "polo, gorra, polo, medias, polo"
pedido=pedido.split(", ")
print(pedido)
print(pedido.count("polo"))
print(len(pedido))


# las listas abarcan mayor cantidad de datos, ya sean strings,floats,ints,etc. permiten repetidos y son editables (es como lo indica una lista donde vas rellenando datos que necesites en conjunto).