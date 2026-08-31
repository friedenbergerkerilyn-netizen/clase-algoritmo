
# EJERCICIO 1 - ACCESO DIRECTO
# Recibe una lista y devuelve únicamente el último elemento.
# Si está vacía, retorna None.
#
# Complejidad: O(1)
# Caso analizado: Todos los casos.
# Justificación: Se accede directamente al último elemento
# mediante su índice, sin recorrer la lista.

def ultimo_elemento(lista):
    if len(lista) == 0:
        return None

    return lista[-1]

# EJERCICIO 2 - BÚSQUEDA LINEAL
# Busca un número recorriendo la lista elemento por elemento.
# Retorna la posición si lo encuentra o -1 si no existe.
# Complejidad: O(N)
# Caso analizado: Peor caso.
# Justificación: En el peor caso se recorren todos los elementos
# de la lista antes de encontrar el objetivo o determinar que no está.

def busqueda_lineal(lista, objetivo):
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i

    return -1

# EJERCICIO 3 - DETECCIÓN DE DUPLICADOS
# Utiliza dos ciclos anidados para comparar los elementos
# entre sí y determinar si existen valores repetidos.
# Complejidad: O(N^2)
# Caso analizado: Peor caso.
# Justificación: Se utilizan dos ciclos anidados, por lo que
# la cantidad de comparaciones crece aproximadamente como N^2.

def tiene_duplicados(lista):
    n = len(lista)

    for i in range(n):
        for j in range(i + 1, n):
            if lista[i] == lista[j]:
                return True

    return False

# EJERCICIO 4 - DIVISIÓN SUCESIVA
# Divide el número entre 2 en cada iteración hasta que sea
# menor o igual a 1. Cuenta la cantidad de divisiones.
# Complejidad: O(log N)
# Caso analizado: Todos los casos.
# Justificación: En cada iteración el valor de N se reduce
# a la mitad, por lo que se necesitan log2(N) iteraciones.

def divisiones_por_dos(n):
    contador = 0

    while n > 1:
        n = n / 2
        contador += 1

    return contador

# EJERCICIO 5 - BÚSQUEDA BINARIA
# Busca un elemento en una lista previamente ordenada.
# En cada paso divide el espacio de búsqueda a la mitad.
# Complejidad: O(log N)
# Caso analizado: Peor caso.
# Justificación: Cada iteración descarta aproximadamente la
# mitad de los elementos restantes.

def busqueda_binaria(lista, objetivo):
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista[medio] == objetivo:
            return medio

        elif lista[medio] < objetivo:
            inicio = medio + 1

        else:
            fin = medio - 1

    return -1

# EJERCICIO 6 - FIBONACCI INEFICIENTE
# Calcula el número de Fibonacci utilizando recursividad.
# La función realiza dos llamadas recursivas por ejecución.
# Complejidad: O(2^N)
# Caso analizado: Peor caso.
# Justificación: Cada llamada genera dos nuevas llamadas
# recursivas, produciendo un crecimiento exponencial.

def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

# EJERCICIO 7 - ITERACIÓN ANIDADA CON SALTOS
# El ciclo exterior recorre desde 0 hasta N.
# El ciclo interior comienza en 1 y multiplica su valor por 2
# en cada iteración.
# Complejidad: O(N log N)
# Caso analizado: Todos los casos.
# Justificación: El ciclo exterior realiza N iteraciones y el
# interior realiza aproximadamente log2(N), dando N * log(N).

def ciclos_anidados(n):
    for i in range(n):

        j = 1

        while j < n:
            j = j * 2

# EJERCICIO 8 - PROCESAMIENTO DE MÚLTIPLES CONJUNTOS
# Recorre primero una lista de tamaño N para obtener su suma.
# Luego recorre una lista de tamaño M para obtener su producto.
# Complejidad: O(N + M)
# Caso analizado: Todos los casos.
# Justificación: Los ciclos son consecutivos, no anidados.
# Por eso sus costos se suman: N + M.

def procesar_listas(lista_N, lista_M):
    suma = 0
    producto = 1

    # Recorremos la lista N
    for elemento in lista_N:
        suma += elemento

    # Recorremos la lista M
    for elemento in lista_M:
        producto *= elemento

    return suma, producto


# EJEMPLOS DE USO
# Ejercicio 1
lista = [10, 20, 30, 40, 50]
print("Ejercicio 1:", ultimo_elemento(lista))

# Ejercicio 2
print("Ejercicio 2:", busqueda_lineal(lista, 30))

# Ejercicio 3
lista_repetida = [1, 2, 3, 4, 2]
print("Ejercicio 3:", tiene_duplicados(lista_repetida))

# Ejercicio 4
print("Ejercicio 4:", divisiones_por_dos(32))

# Ejercicio 5
lista_ordenada = [10, 20, 30, 40, 50, 60]
print("Ejercicio 5:", busqueda_binaria(lista_ordenada, 40))

# Ejercicio 6
print("Ejercicio 6:", fibonacci(10))

# Ejercicio 7
ciclos_anidados(10)
print("Ejercicio 7: ejecutado correctamente")

# Ejercicio 8
lista_N = [1, 2, 3, 4]
lista_M = [2, 3, 4]
print("Ejercicio 8:", procesar_listas(lista_N, lista_M))