#La idea es que tú escribas el código, y solo incluyas comentarios 
# claros y sencillos explicando qué hace cada parte.
#=========================================================================================== Starlyn
# EJERCICIOS PARA PRACTICAR COMENTARIOS Y DOCUMENTACIÓN SIMPLE

# Ejercicio 1: Imprimir saludo personalizado
# Comentario: pide el nombre al usuario e imprime un saludo

nombre = input("Escribe tu nombre: ")  # Pide el nombre al usuario
print("Hola,", nombre)  # Muestra un saludo con el nombre ingresado

# Ejercicio 2: Calcular el doble de un número
# Comentario: pide un número y muestra su doble

numero = int(input("Escribe un número: "))  # Pide un número y lo convierte a entero
print("El doble es:", numero * 2)  # Muestra el doble del número

# Ejercicio 3: Convertir grados Celsius a Fahrenheit
# Comentario: convierte la temperatura de Celsius a Fahrenheit

celsius = float(input("Temperatura en Celsius: "))  # Pide la temperatura en Celsius
fahrenheit = (celsius * 9/5) + 32  # Convierte Celsius a Fahrenheit
print("Temperatura en Fahrenheit:", fahrenheit)  # Muestra el resultado en Fahrenheit

# Ejercicio 4: Revisar si un número es positivo, negativo o cero
# Comentario: evalúa el número ingresado y muestra el resultado

numero = int(input("Escribe un número: "))  # Pide un número para evaluar si es positivo, negativo o cero
if numero > 0:  # Si el número es mayor que 0
    print("Positivo")  # Imprime que es positivo
elif numero < 0:  # Si el número es menor que 0
    print("Negativo")  # Imprime que es negativo
else:  # Si no es mayor ni menor, entonces es cero
    print("Cero")  # Imprime que es cero

# Ejercicio 5: Contar letras de una palabra
# Comentario: pide una palabra e imprime la cantidad de letras

palabra = input("Escribe una palabra: ")  # Pide una palabra al usuario
print("Número de letras:", len(palabra))  # Muestra la cantidad de letras usando len()

# Ejercicio 6: Sumar los números de una lista
# Comentario: suma todos los elementos de una lista y muestra el resultado

numeros = [3, 5, 7, 2, 8]  # Crea una lista con números
suma_total = 0  # Inicializa la suma en 0
for n in numeros:  # Recorre cada número en la lista
    suma_total += n  # Suma cada número a suma_total
print("Suma total:", suma_total)  # Muestra el resultado de la suma

# Ejercicio 7: Mostrar números pares del 1 al 20
# Comentario: recorre los números del 1 al 20 e imprime los pares

for i in range(1, 21):  # Recorre los números del 1 al 20
    if i % 2 == 0:  # Verifica si el número es par
        print(i)  # Muestra el número par

# Ejercicio 8: Función que calcula el cuadrado de un número
# Comentario: define una función y retorna el cuadrado del número

def cuadrado(numero):  # Define una función que calcula el cuadrado
    return numero * numero  # Retorna el número multiplicado por sí mismo
print("El cuadrado de 5 es:", cuadrado(5))  # Llama a la función y muestra el cuadrado de 5

# Ejercicio 9: Lista de frutas y recorrerla
# Comentario: crea una lista de frutas e imprime cada una

frutas = ["manzana", "banana", "cereza"]  # Crea una lista de frutas
for fruta in frutas:  # Recorre cada fruta de la lista
    print("Fruta:", fruta)  # Muestra el nombre de la fruta

# Ejercicio 10: Diccionario de edades
# Comentario: crea un diccionario de personas y sus edades, e imprime cada par

edades = {"Ana": 25, "Luis": 30, "Marta": 22}  # Crea un diccionario con nombres y edades
for nombre, edad in edades.items():  # Recorre el diccionario
    print(nombre, "tiene", edad, "años")  # Muestra el nombre y su edad
