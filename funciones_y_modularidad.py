#La idea es que tú escribas el código, y solo incluyas 
# comentarios claros y sencillos explicando qué hace cada parte.
#=========================================================================================== Starlyn
#============================================================== 
# EJERCICIOS DE FUNCIONES Y MODULARIDAD

# Ejercicio 1: Función que saluda
# Recibe un nombre y devuelve un saludo personalizado

def saludar(nombre):  # Define una función que recibe un nombre
    return "Hola, " + nombre + "!"  # Devuelve un saludo personalizado
print(saludar("Ana"))  # Llama la función y muestra el saludo en pantalla

# Ejercicio 2: Función que suma dos números
# Devuelve la suma de los dos números

def sumar(a, b):  # Define una función que recibe dos números
    return a + b  # Devuelve la suma de los dos números
print("Suma:", sumar(5, 7))  # Llama la función y muestra el resultado

# Ejercicio 3: Función que calcula el área de un rectángulo
# Recibe base y altura y devuelve el área

def area_rectangulo(base, altura):  # Define una función que recibe base y altura
    return base * altura  # Devuelve el área del rectángulo
print("Área:", area_rectangulo(4, 6))  # Calcula y muestra el área

# Ejercicio 4: Función que verifica si un número es par
# Devuelve True si es par, False si es impar

def es_par(numero):  # Define una función que recibe un número
    return numero % 2 == 0  # Devuelve True si el número es par, False si es impar
print("Es par?", es_par(8))  # Verifica si 8 es par y muestra el resultado

# Ejercicio 5: Función que encuentra el máximo de una lista
# Recibe una lista y devuelve el número más grande

def maximo_lista(lista):  # Define una función que recibe una lista
    maximo = lista[0]  # Toma el primer elemento como el máximo inicial
    for n in lista:  # Recorre cada número de la lista
        if n > maximo:  # Si encuentra un número mayor que el máximo actual
            maximo = n  # Actualiza el máximo
    return maximo  # Devuelve el número más grande encontrado
print("Máximo:", maximo_lista([3, 7, 2, 9, 5]))  # Llama la función y muestra el máximo

# Ejercicio 6: Función que convierte Celsius a Fahrenheit
# Recibe grados Celsius y devuelve Fahrenheit

def celsius_a_fahrenheit(c):  # Define una función que recibe grados Celsius
    return (c * 9/5) + 32  # Convierte y devuelve en grados Fahrenheit
print("Fahrenheit:", celsius_a_fahrenheit(25))  # Convierte 25°C y lo muestra

# Ejercicio 7: Función que calcula la longitud de una palabra
# Recibe una palabra y devuelve el número de caracteres

def longitud_palabra(palabra):  # Define una función que recibe una palabra
    return len(palabra)  # Devuelve el número de caracteres de la palabra
print("Longitud:", longitud_palabra("Python"))  # Muestra la longitud de la palabra

# Ejercicio 8: Función que imprime elementos de una lista
# Recibe una lista y los imprime línea por línea

def mostrar_lista(lista):  # Define una función que recibe una lista
    for item in lista:  # Recorre cada elemento de la lista
        print("Elemento:", item)  # Muestra cada elemento en pantalla
mostrar_lista(["manzana", "pera", "cereza"])  # Llama la función con una lista de frutas

# Ejercicio 9: Función que verifica si un número está en una lista
# Devuelve True si el número está, False si no

def esta_en_lista(numero, lista):  # Define una función que recibe un número y una lista
    return numero in lista  # Devuelve True si el número está en la lista, False si no
print("Está en la lista?", esta_en_lista(5, [1, 2, 5, 7]))  # Verifica si 5 está en la lista

# Ejercicio 10: Función modular que usa otras funciones
# Recibe varias parejas de base y altura y calcula áreas usando la función area_rectangulo

def calcular_varios_areas(rectangulos):  # Define una función que recibe varias parejas de base y altura
    for base, altura in rectangulos:  # Recorre cada pareja de base y altura
        print("Área:", area_rectangulo(base, altura))  # Calcula y muestra el área de cada rectángulo
calcular_varios_areas([(2,3), (4,5), (6,7)])  # Llama la función con una lista de rectángulos
