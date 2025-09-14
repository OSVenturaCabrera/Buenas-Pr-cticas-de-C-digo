#=========================================================================================== Israel

#Cada ejercicio contiene código antiguo o “feo”, 
# y tu tarea será mejorarlo aplicando nombres claros, 
# modularidad, indentación correcta y comentarios simples.
# Tarea

# EJERCICIOS DE REFACTORIZACIÓN

# Ejercicio 1
# Código antiguo: sumar números pares de una lista
l = [1,2,3,4,5,6]
s = 0
for i in l:
  if i%2==0:
    s=s+i
print(s)

# Ejercicio 2
# Código antiguo: imprimir saludo varias veces
for x in range(3):
 print("Hola")
 
# Ejercicio 3
# Código antiguo: calcular área de un triángulo
b=5
h=10
a=b*h/2
print(a)

# Ejercicio 4
# Código antiguo: encontrar el máximo de tres números
a=5
b=8
c=3
if a>b and a>c:
 print(a)
elif b>c:
 print(b)
else:
 print(c)

# Ejercicio 5
# Código antiguo: lista de frutas con repetición
frutas=["manzana","pera","uva","manzana"]
for f in frutas:
 print(f)

# Ejercicio 6
# Código antiguo: verificar si un número es positivo, negativo o cero
n=-3
if n>0:
 print("Positivo")
elif n<0:
 print("Negativo")
else:
 print("Cero")

# Ejercicio 7
# Código antiguo: contar letras en palabras de una lista
palabras=["sol","cielo","mar","estrella"]
for p in palabras:
 print(len(p))

# Ejercicio 8
# Código antiguo: convertir Celsius a Fahrenheit
c=25
f=c*9/5+32
print(f)

# Ejercicio 9
# Código antiguo: imprimir números del 1 al 10
for i in range(1,11):
 print(i)

# Ejercicio 10
# Código antiguo: diccionario de estudiantes
e={"Ana":85,"Luis":92,"Marta":78}
for k,v in e.items():
 print(k,v)
