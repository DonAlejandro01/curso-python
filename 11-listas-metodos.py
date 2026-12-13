lenguajes = ["Python", "JavaScript","SQL","R","Astro","PHH","Java"]
print(len(lenguajes))
lenguajes.insert(3,"GO") # Para poder insertar el elemento en la cuarto elementoprint(len(lenguajes))
print(lenguajes)

#Eliminar elementos
lenguajes.remove("JavaScript")# Tiene que ser el elemnto dentro del listado
print(lenguajes)

# Limpiar el listado 
lenguajes.clear()
print(lenguajes)

#Para saber la cantidad de elemntos que hay en listado
print(len(lenguajes))