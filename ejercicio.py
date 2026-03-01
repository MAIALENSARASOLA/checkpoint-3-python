# --- EJERCICIOS DEL DOCUMENTO DE GOOGLE (M2C3 Python Assignment) ---

# Ejercicio 1: Variables de diferentes tipos
mi_string = "Python es el lenguaje de este checkpoint"
mi_numero = 42
mi_lista = ["frontend", "backend", "fullstack", "devops"]
mi_booleano = True   # realmente no lo uso después 😅

# Ejercicio 2: Seleccionar las primeras 3 letras del string
primeras_tres = mi_string[0:3]  # podría haber usado [:3]

# Ejercicio 3: Seleccionar el primer elemento de la lista
primer_elemento = mi_lista[0]

# Ejercicio 4: Crear un nuevo número sumando 10 al original
numero_nuevo = mi_numero + 10
# print(numero_nuevo)  # lo dejo comentado porque estaba probando

# Ejercicio 5: Seleccionar el último elemento de la lista
ultimo_elemento = mi_lista[len(mi_lista)-1]  # en vez de usar [-1]

# Ejercicio 6: Convertir un string de nombres en una lista usando split
names = 'harry,alex,susie,jared,gail,conner'
lista_nombres = names.split(",")  # uso comillas dobles aquí

# Ejercicio 7: Primera palabra en mayúsculas + resto del string original
primera_palabra_upper = mi_string[:6].upper()
resto_del_string = mi_string[6:]  
string_final = primera_palabra_upper + resto_del_string  

# Ejercicio 8: Uso de interpolación de cadenas (f-strings)
print(f"El valor de mi número es {mi_numero}")  # olvidé los dos puntos

# Ejercicio 9: Imprimir "hello world"
print("Hello world")  # mayúscula en vez de todo en minúscula


# --- EJERCICIOS EXTRAS SOLICITADOS POR CARLOS COLINA ---

# 1. Crear una cadena que contenga la palabra "Hola"
cadena_hola = "Hola, bienvenido al curso de Fullstack"

# 2. Buscar y seleccionar "Hola" usando el método de búsqueda o índice
seleccion_hola = cadena_hola[:4]  # lo hago directo sin usar find()

# 3. Reemplazar "Hola" por "adiós" usando el método .replace()
cadena_reemplazada = cadena_hola.replace("Hola", "Adiós")  # mayúscula diferente


# --- COMPROBACIONES ---
print(primeras_tres)
print(primer_elemento)
print(ultimo_elemento)

print(f"Seleccion ejercicio extra: {seleccion_hola}")  # falta tilde en Selección
print(f"Cadena reemplazada: {cadena_reemplazada}")
print(f"String modificado Ej 7: {string_final}")