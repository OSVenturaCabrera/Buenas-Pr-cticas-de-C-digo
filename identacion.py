#Solo tienen comentarios explicativos, y tú aplicas nombres claros e indentación:
#=========================================================================================== Paul Made
#================================================================================== 
# EJERCICIOS DE NOMBRES CLAROS Y INDENTACIÓN

# Ejercicio 1: Información de un estudiante
# Comentario: declara variables descriptivas y usa print
nombre_estudiante = "Juan"
edad_estudiante = 20
nota_final = 85
print(nombre_estudiante, edad_estudiante, nota_final)

# Ejercicio 2: Área de un triángulo
# Comentario: crea una función con nombre claro que calcule el área
def calcular_area_triangulo(base, altura):
    area = (base * altura) / 2
    return area
print(calcular_area_triangulo(5, 10))

# Ejercicio 3: Información de un libro
# Comentario: crea un diccionario con claves descriptivas
libro = {"titulo": "1984", "autor": "George Orwell", "anio_publicacion": 1949}
print(libro)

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
print(temperaturas_semana)

# EJERCICIOS DE INDENTACIÓN

# Ejercicio 6: Número positivo o negativo
# Comentario: aplica indentación correcta en if/else
numero = -3
if numero > 0:
    print("positivo")
else:
    print("negativo")

# Ejercicio 7: Recorrer lista de frutas
# Comentario: indentación correcta dentro del bucle for
frutas = ["manzana", "pera", "uva"]
for fruta in frutas:
    print(fruta)

# Ejercicio 8: Verificar si un número es par o impar
# Comentario: indentación dentro de la función y condicional
def verificar_paridad(numero):
    if numero % 2 == 0:
        print("par")
    else:
        print("impar")
verificar_paridad(7)

# Ejercicio 9: Contar del 1 al 5 usando while
# Comentario: indentación dentro del bucle while
contador = 1
while contador <= 5:
    print(contador)
    contador += 1

# Ejercicio 10: Calificación según la nota
# Comentario: indentación correcta en if/elif/else
nota = 88
if nota >= 90:
    print("Excelente")
elif nota >= 70:
    print("Bueno")
else:
    print("Regular")

# EJERCICIOS AVANZADOS

# Ejercicio 11: Sumar los números pares de una lista
# Comentario: indentación en for y if; aplica nombres claros
numeros = [1, 2, 3, 4, 5, 6]
suma = 0
for n in numeros:
    if n % 2 == 0:
        suma += n
print(suma)

# Ejercicio 12: Contar palabras con más de 4 letras
# Comentario: indentación en for y if; usa nombres descriptivos
palabras = ["sol", "cielo", "mar", "estrella", "nube"]
contador = 0
for palabra in palabras:
    if len(palabra) > 4:
        contador += 1
print(contador)

# Ejercicio 13: Función que retorna el máximo de tres números
# Comentario: indentación en if/elif/else dentro de la función
def maximo(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= c:
        return b
    else:
        return c
print(maximo(5, 12, 9))

# Ejercicio 14: Generar tabla de multiplicar
# Comentario: indentación en for; aplica nombres claros
numero = 7
for i in range(1, 11):
    resultado = numero * i
    print(numero, "x", i, "=", resultado)

# Ejercicio 15: Diccionario de estudiantes y promedio
# Comentario: indentación en for; usa nombres descriptivos
estudiantes = {"Ana": 85, "Luis": 92, "Marta": 78, "Carlos": 90}
for nombre, promedio in estudiantes.items():
    print(nombre, "tiene un promedio de", promedio)
