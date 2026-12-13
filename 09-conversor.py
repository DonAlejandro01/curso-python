# Hacer un conversor de temperatura
temperatura = float(input("Ingresa la temparatura que quieres cambiar: "))
eleccion = input("F para Fahrenheit o C para Celsius: ").upper()


if eleccion == "F":
    print((temperatura * 1.8) + 32)
elif eleccion == "C":
    print((temperatura - 32) / 1.8)
else:
    print("No es una opcion valida")
   