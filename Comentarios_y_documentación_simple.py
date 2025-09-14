#La idea es que tú escribas el código, y solo incluyas comentarios 
# claros y sencillos explicando qué hace cada parte.
#==================================================================================== Israel Ulloa Estevez
# EJERCICIOS PARA PRACTICAR COMENTARIOS Y DOCUMENTACIÓN SIMPLE

# Ejercicio 1: Imprimir saludo personalizado
# Comentario: pide el nombre al usuario e imprime un saludo

nombre = input("Escribe tu nombre: ") # aqui pido al usuario su nombre.
print("Hola,", nombre) # muestro su nombre en consola.

# Ejercicio 2: Calcular el doble de un número
# Comentario: pide un número y muestra su doble

numero = int(input("Escribe un número: ")) # aqui pido un entero.
print("El doble es:", numero * 2) # muestro el num por 2.

# Ejercicio 3: Convertir grados Celsius a Fahrenheit
# Comentario: convierte la temperatura de Celsius a Fahrenheit

celsius = float(input("Temperatura en Celsius: ")) # pido un numero decimal para 
fahrenheit = (celsius * 9/5) + 32 # uso el dato de 'celsius' y uso la formula para 'fahrenheit'
print("Temperatura en Fahrenheit:", fahrenheit) # muestro el resultado del calculo

# Ejercicio 4: Revisar si un número es positivo, negativo o cero
# Comentario: evalúa el número ingresado y muestra el resultado

numero = int(input("Escribe un número: ")) # pido un numero 'entero' cualquira.
if numero > 0: # evaluo si es mayor a 'cero'.
    print("Positivo") # muestro que es positivo.
elif numero < 0: # evaluo si es menor a 'cero'.
    print("Negativo") # muestro que es negativo.
else: # sino no es mayor o menor a 'cero' entonces es 'cero'.
    print("Cero") # muestro que es 'cero'.

# Ejercicio 5: Contar letras de una palabra
# Comentario: pide una palabra e imprime la cantidad de letras

palabra = input("Escribe una palabra: ") # pido una palabra en 'string'.
print("Número de letras:", len(palabra)) # muestro la cantidad de letras de dicho 'nombre'.

# Ejercicio 6: Sumar los números de una lista
# Comentario: suma todos los elementos de una lista y muestra el resultado

numeros = [3, 5, 7, 2, 8] # creo una lista con algunos numeros.
suma_total = 0 # inicializa la varible suma. 
for n in numeros: # para la var 'n' recorera 'numeros' que es la lista
    suma_total += n # sumamos el valor de 'n' a la 'suma'
print("Suma total:", suma_total) # mostramos el resultado al final.

# Ejercicio 7: Mostrar números pares del 1 al 20
# Comentario: recorre los números del 1 al 20 e imprime los pares

for i in range(1, 21): # inicia desde el '1' hasta '21' en total 20 veces.
    if i % 2 == 0: # esta formula comprueba los numeros pares
        print(i) # imprime dicho numero

# Ejercicio 8: Función que calcula el cuadrado de un número
# Comentario: define una función y retorna el cuadrado del número

def cuadrado(numero): # definimos una funcion 'cuadrado' con un parametro
    return numero * numero # devolvemos dicho parametro multiplicdo por si mismo.
print("El cuadrado de 5 es:", cuadrado(5)) # imprimo un ejemplo de la funcion con el '5'.

# Ejercicio 9: Lista de frutas y recorrerla
# Comentario: crea una lista de frutas e imprime cada una

frutas = ["manzana", "banana", "cereza"] # creamos una lista de de frutas
for fruta in frutas: # busca una 'fruta' en la lista de 'frutas'
    print("Fruta:", fruta) # muestro el resultado de dichas 'frutas'.

# Ejercicio 10: Diccionario de edades
# Comentario: crea un diccionario de personas y sus edades, e imprime cada par
edades = {"Ana": 25, "Luis": 30, "Marta": 22} # creo un diccionario con 'nombres y edades'
for nombre, edad in edades.items(): # utilizo 'nombre y edad' para los datos del diccionario.
    print(nombre, "tiene", edad, "años") # muestro en pantalla los datos de ambos.
