#Solo tienen comentarios explicativos, y tú aplicas nombres claros e indentación:
#=========================================================================================== Starlyn
#================================================================================== 
# EJERCICIOS DE NOMBRES CLAROS Y INDENTACIÓN

# Ejercicio 1: Información de un estudiante
# Comentario: declara variables descriptivas y usa print

nombre_estudiante = "Juan"
edad_estudiante = 20
nota_final = 85

print("Nombre:", nombre_estudiante)
print("Edad:", edad_estudiante)
print("Nota final:", nota_final)

# Ejercicio 2: Área de un triángulo
# Comentario: crea una función con nombre claro que calcule el área

def calcular_area_triangulo(base, altura):
    """
    Calcula el área de un triángulo dados la base y la altura.
    """
    return (base * altura) / 2

print("Área del triángulo:", calcular_area_triangulo(5, 10))


# Ejercicio 3: Información de un libro
# Comentario: crea un diccionario con claves descriptivas

libro = {
    "titulo": "1984",
    "autor": "George Orwell",
    "anio_publicacion": 1949
}

print("Libro:", libro["titulo"])
print("Autor:", libro["autor"])
print("Año de publicación:", libro["anio_publicacion"])


# Ejercicio 4: Suma de tres números
# Comentario: usa nombres claros para las variables y suma

numero1 = 5
numero2 = 10
numero3 = 3
suma_total = numero1 + numero2 + numero3
print(suma_total)

# Ejercicio 5: Lista de temperaturas semanales
# Comentario: usa un nombre descriptivo para la lista

temperaturas_semana = [30, 32, 28, 27, 31, 29, 33]
print("Temperaturas de la semana:", temperaturas_semana)

# EJERCICIOS DE INDENTACIÓN

# Ejercicio 6: Número positivo o negativo
# Comentario: aplica indentación correcta en if/else
numero = -3

if numero > 0:
    print("El número es positivo")
else:
    print("El número es negativo")

# Ejercicio 7: Recorrer lista de frutas
# Comentario: indentación correcta dentro del bucle for

frutas = ["manzana", "pera", "uva"]

for fruta in frutas:
    print("Fruta:", fruta)


# Ejercicio 8: Verificar si un número es par o impar
# Comentario: indentación dentro de la función y condicional

def verificar_paridad(numero):
    """
    Verifica si un número es par o impar e imprime el resultado.
    """
    if numero % 2 == 0:
        print("Es par")
    else:
        print("Es impar")

verificar_paridad(7)


# Ejercicio 9: Contar del 1 al 5 usando while
# Comentario: indentación dentro del bucle while

contador = 1

while contador <= 5:
    print("Contador:", contador)
    contador += 1


# Ejercicio 10: Calificación según la nota
# Comentario: indentación correcta en if/elif/else

nota = 88

if nota >= 90:
    print("Calificación: Excelente")
elif nota >= 70:
    print("Calificación: Bueno")
else:
    print("Calificación: Regular")


# EJERCICIOS AVANZADOS

# Ejercicio 11: Sumar los números pares de una lista
# Comentario: indentación en for y if; aplica nombres claros

numeros = [1, 2, 3, 4, 5, 6]
suma_pares = sum([n for n in numeros if n % 2 == 0])

print("Suma de números pares:", suma_pares)


# Ejercicio 12: Contar palabras con más de 4 letras
# Comentario: indentación en for y if; usa nombres descriptivos

palabras = ["sol", "cielo", "mar", "estrella", "nube"]
palabras_largas = [p for p in palabras if len(p) > 4]

print("Cantidad de palabras con más de 4 letras:", len(palabras_largas))


# Ejercicio 13: Función que retorna el máximo de tres números
# Comentario: indentación en if/elif/else dentro de la función

def obtener_maximo(a, b, c):
    """
    Retorna el valor máximo entre tres números.
    """
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c

print("Máximo:", obtener_maximo(5, 12, 9))


# Ejercicio 14: Generar tabla de multiplicar
# Comentario: indentación en for; aplica nombres claros

numero_tabla = 7

for i in range(1, 11):
    print(f"{numero_tabla} x {i} = {numero_tabla * i}")


# Ejercicio 15: Diccionario de estudiantes y promedio
# Comentario: indentación en for; usa nombres descriptivos

promedios_estudiantes = {
    "Ana": 85,
    "Luis": 92,
    "Marta": 78,
    "Carlos": 90
}

for nombre, promedio in promedios_estudiantes.items():
    print(f"{nombre} tiene un promedio de {promedio}")
