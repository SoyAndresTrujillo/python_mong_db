# **********************  Tipos valiables Fuertemente tipadas ****************

entero: int = 10  # Entero (int)
flotante: float = 10.5  # Flotante (float)
cadena: str = "Hola, mundo"  # Cadena de texto (str)
booleano: bool = True  # Booleano (bool)
lista: list = [1, 2, 3, 4]  # Lista (list)
tupla: tuple = (1, 2, 3)  # Tupla (tuple)
diccionario: dict = {"nombre": "Juan", "edad": 30}  # Diccionario (dict)


# *************************** Operaciones basicas *****************************

suma = 5 + 3
resta = 10 - 2
multiplicacion = 4 * 3
division = 10 / 2  # Devuelve un flotante
modulo = 10 % 3  # Residuo de la división
exponente = 2 ** 3  # Potencia


# ******************************** Comentarios e impresiones   ****************

"""
Comentarios grandes
"""

# Comentarios cortos

#Impresion e interpolacion de cadenas
print("Hola mundo")
print("El numero es: " + str(suma))
print(f"El numero es: {suma}")


# ************************************ Condicionales ************************

# Condicionales
numero = 10
if numero > 0:
    print("El número es positivo")
elif numero == 0:
    print("El número es cero")
else:
    print("El número es negativo")


# ***********************************  Ciclos ********************************

# Bucle for
for i in range(5):  # De 0 a 4
    print(f"Iteración {i}")
    
    
# Bucle foreach
colores = ["rojo", "verde", "azul"]

for color in colores:
    print(color)
    

# Bucle while
contador = 0

while contador < 5:
    print(f"Contador: {contador}")
    contador += 1  # contador = contador + 1

contador = 0
while contador < len(colores):
    print(f"Contador: {contador}")
    contador += 1


# *********************************** Listas ********************************

# Lista vacía
mi_lista = []

# Lista con elementos
numeros = [1, 2, 3, 4, 5]

# Lista mixta con diferentes tipos de datos
mixta = [1, "Hola", True, 3.14]



numeros = [10, 20, 30, 40]

print(numeros[0])  # Imprime: 10
print(numeros[2])  # Imprime: 30


# numeros negativos cuentan de atras hacia delante
print(numeros[-1])  # Imprime: 40
print(numeros[-2])  # Imprime: 30



numeros = [10, 20, 30, 40]
numeros[1] = 25  # Cambia el segundo elemento
print(numeros)  # Imprime: [10, 25, 30, 40]

# agrega al final
numeros = [10, 20, 30]
numeros.append(40)
print(numeros)  # Imprime: [10, 20, 30, 40]


# agrega en un punto especifico
numeros = [10, 20, 30]
numeros.insert(1, 15)
print(numeros)  # Imprime: [10, 15, 20, 30]

# agrega de un iterable a otro
numeros = [10, 20]
numeros.extend([30, 40])
print(numeros)  # Imprime: [10, 20, 30, 40]

# remueve el primer valor encontrado
numeros = [10, 20, 30, 20]
numeros.remove(20)
print(numeros)  # Imprime: [10, 30, 20]

# Elimina el ultimo, pero en su misma linea lo devuelve
numeros = [10, 20, 30]
ultimo = numeros.pop()
print(ultimo)  # Imprime: 30
print(numeros)  # Imprime: [10, 20]


# Elimina por posicion
numeros = [10, 20, 30]
del numeros[1]  # Elimina el segundo elemento
print(numeros)  # Imprime: [10, 30]

# foreach de lista
numeros = [10, 20, 30]

for numero in numeros:
    print(numero)
 
# foreach de lista con indice
numeros = [10, 20, 30]

for indice, numero in enumerate(numeros):
    print(f"Índice: {indice}, Valor: {numero}")

# puedo hacer busqueda en un if de una lista
numeros = [10, 20, 30]
if 20 in numeros:
    print("El 20 está en la lista")
    
# Obtiene sublistas
numeros = [10, 20, 30, 40, 50]

sublista = numeros[1:4]  # Obtiene los elementos en las posiciones 1 a 3
print(sublista)  # Imprime: [20, 30, 40]

# Ordena lista
numeros = [30, 10, 20]
numeros.sort()  # Ordena la lista en su lugar
print(numeros)  # Imprime: [10, 20, 30]

# Uso de sorted() para obtener una nueva lista ordenada sin modificar la original
nueva_lista = sorted(numeros, reverse=True)
print(nueva_lista)  # Imprime: [30, 20, 10]


#conocer la longitud
numeros = [10, 20, 30]
print(len(numeros))  # Imprime: 3

# Genereracion de matrices
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Acceder al elemento en la fila 2, columna 3
print(matriz[1][2])  # Imprime: 6

# Recorre matrices 
# Recorrer filas
for fila in matriz:
    # Recorrer columnas en cada fila
    for elemento in fila:
        print(elemento, end=' ')
    print()  # Nueva línea después de cada fila
 

# *********************************** Diccionarios *************************

#crear un diccionario vacio
diccionario = {}

# crear un diccionario con data
diccionario = {
    "nombre": "Juan", 
    "edad": 30
}
print(diccionario["nombre"])

# Agregar un nuevo par clave-valor
diccionario["ciudad"] = "Madrid"
print(diccionario)

# Acceder a un dato, si no existe manejar un default
edad = diccionario.get("edad", "No disponible")
print(edad)  # Salida: 30

altura = diccionario.get("altura", "No disponible")
print(altura)  # Salida: No disponible

# Modificacion de un valor
diccionario["edad"] = 31

# Eliminar elemento
del diccionario["ciudad"]

edad = diccionario.pop("edad", "No disponible")
print(edad)  # Salida: 31

# Ciclo en diccionarios
for clave in diccionario:
    print(clave, diccionario[clave])

# Ciclo sobre los valores del diccionario
for valor in diccionario.values():
    print(valor)

# Ciclo en claves y valores a la vez
for clave, valor in diccionario.items():
    print(clave, valor)

# Obtener claves
claves = diccionario.keys()
print(claves)  # Salida: dict_keys(['nombre', 'altura'])

# Obtener valores
valores = diccionario.values()
print(valores)  # Salida: dict_values(['Ana', 1.75])

# Obtener los items del diccionario
items = diccionario.items()
print(items)  # Salida: dict_items([('nombre', 'Ana'), ('altura', 1.75)])

# Copiar un diccionario
diccionario_copia = diccionario.copy()

# *********************************** Funciones *************************

# Función que suma dos números
def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print(f"La suma es: {resultado}")

# Función con anotaciones de tipo
def sumarAnotacion(a: int, b: int) -> int:
    return a + b

resultado = sumarAnotacion(5, 3)
print(resultado)  # Esto imprimirá 8


# ******************************** Manejo de excepciones *********************

try:
    division = 10 / 0
except ZeroDivisionError:
    print("Error: División por cero")
finally:
    print("Este bloque se ejecuta siempre")

# ******************************** Recepcion de data *********************

nombre = input("¿Cuál es tu nombre? ")
print(f"Hola, {nombre}")

# ******************************** Uso de librerias *********************
import math

# Usar el módulo math para calcular la raíz cuadrada
raiz = math.sqrt(25)
print(raiz)


# ******************************* match ********************************
x = 2

match x:
    case 2: 
        print("DOS")
    case 3: 
        print("TRES")
    case _:
        print("NEXT")