#Cada ejercicio incluye una función simple que tendrás que probar usando unittest. 
# La idea es que escribas pruebas unitarias para distintos casos 
# y verifiques que tu código funciona correctamente.
#===================================================================================================== 
#=========================================================================================== Paul Made

#Qué debes hacer:
#Crear un archivo separado test_funciones.py. ya esta creado solo tienes que ir hacer las pruebas ahi
#Importar unittest y las funciones a probar.
#Escribir una clase de prueba para cada función usando unittest.TestCase.
#Escribir varios métodos de prueba con distintos casos, usando assertEqual, assertTrue, assertFalse.
#Ejecutar las pruebas para comprobar que todo funciona.
#=======================================================================================================

# EJERCICIOS DE PRUEBAS UNITARIAS BÁSICAS

# Ejercicio 1: Función que suma dos números
def sumar(a, b):
    return a + b

# Ejercicio 2: Función que verifica si un número es par
def es_par(numero):
    return numero % 2 == 0

# Ejercicio 3: Función que encuentra el máximo de tres números
def maximo(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c

# Ejercicio 4: Función que convierte Celsius a Fahrenheit
def celsius_a_fahrenheit(c):
    return (c * 9/5) + 32

# Ejercicio 5: Función que calcula la longitud de una palabra
def longitud_palabra(palabra):
    return len(palabra)

# Ejercicio 6: Función que multiplica dos números
def multiplicar(a, b):
    return a * b

# Ejercicio 7: Función que devuelve el elemento mayor de una lista
def mayor_lista(lista):
    return max(lista)

# Ejercicio 8: Función que revisa si un número está en una lista
def esta_en_lista(numero, lista):
    return numero in lista

# Ejercicio 9: Función que devuelve True si un número es negativo
def es_negativo(numero):
    return numero < 0

# Ejercicio 10: Función que calcula el promedio de una lista de números
def promedio(lista):
    if len(lista) == 0:
        return 0
    return sum(lista)/len(lista)
