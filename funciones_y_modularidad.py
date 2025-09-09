#La idea es que tú escribas el código, y solo incluyas 
# comentarios claros y sencillos explicando qué hace cada parte.
#=========================================================================================== Paul Made
#============================================================== 
# EJERCICIOS DE FUNCIONES Y MODULARIDAD

# Ejercicio 1: Función que saluda
# Recibe un nombre y devuelve un saludo personalizado
def saludar(nombre):
    return "Hola, " + nombre + "!"
print(saludar("Ana"))

# Ejercicio 2: Función que suma dos números
# Devuelve la suma de los dos números
def sumar(a, b):
    return a + b
print("Suma:", sumar(5, 7))

# Ejercicio 3: Función que calcula el área de un rectángulo
# Recibe base y altura y devuelve el área
def area_rectangulo(base, altura):
    return base * altura
print("Área:", area_rectangulo(4, 6))

# Ejercicio 4: Función que verifica si un número es par
# Devuelve True si es par, False si es impar
def es_par(numero):
    return numero % 2 == 0
print("Es par?", es_par(8))

# Ejercicio 5: Función que encuentra el máximo de una lista
# Recibe una lista y devuelve el número más grande
def maximo_lista(lista):
    maximo = lista[0]
    for n in lista:
        if n > maximo:
            maximo = n
    return maximo
print("Máximo:", maximo_lista([3, 7, 2, 9, 5]))

# Ejercicio 6: Función que convierte Celsius a Fahrenheit
# Recibe grados Celsius y devuelve Fahrenheit
def celsius_a_fahrenheit(c):
    return (c * 9/5) + 32
print("Fahrenheit:", celsius_a_fahrenheit(25))

# Ejercicio 7: Función que calcula la longitud de una palabra
# Recibe una palabra y devuelve el número de caracteres
def longitud_palabra(palabra):
    return len(palabra)
print("Longitud:", longitud_palabra("Python"))

# Ejercicio 8: Función que imprime elementos de una lista
# Recibe una lista y los imprime línea por línea
def mostrar_lista(lista):
    for item in lista:
        print("Elemento:", item)
mostrar_lista(["manzana", "pera", "cereza"])

# Ejercicio 9: Función que verifica si un número está en una lista
# Devuelve True si el número está, False si no
def esta_en_lista(numero, lista):
    return numero in lista
print("Está en la lista?", esta_en_lista(5, [1, 2, 5, 7]))

# Ejercicio 10: Función modular que usa otras funciones
# Recibe varias parejas de base y altura y calcula áreas usando la función area_rectangulo
def calcular_varios_areas(rectangulos):
    for base, altura in rectangulos:
        print("Área:", area_rectangulo(base, altura))
calcular_varios_areas([(2,3), (4,5), (6,7)])
