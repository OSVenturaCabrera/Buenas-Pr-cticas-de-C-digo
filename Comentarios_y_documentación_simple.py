#La idea es que tú escribas el código, y solo incluyas comentarios 
# claros y sencillos explicando qué hace cada parte.
#=========================================================================================== Paul Made
# EJERCICIOS PARA PRACTICAR COMENTARIOS Y DOCUMENTACIÓN SIMPLE

# Ejercicio 1: Imprimir saludo personalizado
# Comentario: pide el nombre al usuario e imprime un saludo
nombre = input("Escribe tu nombre: ")
print("Hola,", nombre)

# Ejercicio 2: Calcular el doble de un número
# Comentario: pide un número y muestra su doble
numero = int(input("Escribe un número: "))
print("El doble es:", numero * 2)

# Ejercicio 3: Convertir grados Celsius a Fahrenheit
# Comentario: convierte la temperatura de Celsius a Fahrenheit
celsius = float(input("Temperatura en Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperatura en Fahrenheit:", fahrenheit)

# Ejercicio 4: Revisar si un número es positivo, negativo o cero
# Comentario: evalúa el número ingresado y muestra el resultado
numero = int(input("Escribe un número: "))
if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Cero")

# Ejercicio 5: Contar letras de una palabra
# Comentario: pide una palabra e imprime la cantidad de letras
palabra = input("Escribe una palabra: ")
print("Número de letras:", len(palabra))

# Ejercicio 6: Sumar los números de una lista
# Comentario: suma todos los elementos de una lista y muestra el resultado
numeros = [3, 5, 7, 2, 8]
suma_total = 0
for n in numeros:
    suma_total += n
print("Suma total:", suma_total)

# Ejercicio 7: Mostrar números pares del 1 al 20
# Comentario: recorre los números del 1 al 20 e imprime los pares
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# Ejercicio 8: Función que calcula el cuadrado de un número
# Comentario: define una función y retorna el cuadrado del número
def cuadrado(numero):
    return numero * numero

print("El cuadrado de 5 es:", cuadrado(5))

# Ejercicio 9: Lista de frutas y recorrerla
# Comentario: crea una lista de frutas e imprime cada una
frutas = ["manzana", "banana", "cereza"]
for fruta in frutas:
    print("Fruta:", fruta)

# Ejercicio 10: Diccionario de edades
# Comentario: crea un diccionario de personas y sus edades, e imprime cada par
edades = {"Ana": 25, "Luis": 30, "Marta": 22}
for nombre, edad in edades.items():
    print(nombre, "tiene", edad, "años")
