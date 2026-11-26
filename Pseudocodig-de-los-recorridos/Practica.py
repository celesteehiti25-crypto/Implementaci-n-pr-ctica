
from collections import deque


# Clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


# INSERCION DE NODOS
def insertar(nodo, valor):
    if nodo is None:
        return Nodo(valor)

    if valor < nodo.valor:
        nodo.izquierdo = insertar(nodo.izquierdo, valor)

    elif valor > nodo.valor:
        nodo.derecho = insertar(nodo.derecho, valor)

    return nodo


# RECORRIDO PREORDEN
def preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=" ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)


# RECORRIDO INORDEN
def inorden(nodo):
    if nodo is not None:
        inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        inorden(nodo.derecho)


# RECORRIDO POSTORDEN
def postorden(nodo):
    if nodo is not None:
        postorden(nodo.izquierdo)
        postorden(nodo.derecho)
        print(nodo.valor, end=" ")


# RECORRIDO POR NIVELES
def por_niveles(raiz):
    if raiz is None:
        return

    cola = deque()
    cola.append(raiz)

    while cola:
        nodo = cola.popleft()
        print(nodo.valor, end=" ")

        if nodo.izquierdo is not None:
            cola.append(nodo.izquierdo)

        if nodo.derecho is not None:
            cola.append(nodo.derecho)


# BUSQUEDA DE NODOS
def buscar(nodo, valor):
    if nodo is None:
        return False

    if nodo.valor == valor:
        return True

    if valor < nodo.valor:
        return buscar(nodo.izquierdo, valor)

    else:
        return buscar(nodo.derecho, valor)


# ENCONTRAR EL VALOR MINIMO
def encontrar_minimo(nodo):
    while nodo.izquierdo is not None:
        nodo = nodo.izquierdo

    return nodo


# ELIMINACION DE NODOS
def eliminar(nodo, valor):

    if nodo is None:
        return None

    if valor < nodo.valor:
        nodo.izquierdo = eliminar(nodo.izquierdo, valor)

    elif valor > nodo.valor:
        nodo.derecho = eliminar(nodo.derecho, valor)

    else:

        # Caso 1 y 2: Sin hijos o con un solo hijo
        if nodo.izquierdo is None:
            return nodo.derecho

        if nodo.derecho is None:
            return nodo.izquierdo

        # Caso 3: Nodo con dos hijos
        sucesor = encontrar_minimo(nodo.derecho)
        nodo.valor = sucesor.valor
        nodo.derecho = eliminar(nodo.derecho, sucesor.valor)

    return nodo


# PROGRAMA PRINCIPAL
if __name__ == "__main__":

    raiz = None

    # Valores que se insertaran en el arbol
    valores = [50, 30, 70, 20, 40, 60, 80]

    for valor in valores:
        raiz = insertar(raiz, valor)

    print("========================================")
    print("    ARBOL BINARIO DE BUSQUEDA (ABB)")
    print("========================================")

    # Recorridos
    print("\nPreorden:", end=" ")
    preorden(raiz)

    print("\nInorden:", end=" ")
    inorden(raiz)

    print("\nPostorden:", end=" ")
    postorden(raiz)

    print("\nPor niveles:", end=" ")
    por_niveles(raiz)

    # Busqueda de valores
    print("\n\nBuscar 60:", buscar(raiz, 60))
    print("Buscar 90:", buscar(raiz, 90))

    # Eliminacion de un nodo
    raiz = eliminar(raiz, 20)

    # Mostrar el arbol despues de eliminar
    print("\nInorden después de eliminar 20:", end=" ")
    inorden(raiz)

    print("\n\n========================================")
    print("Programa finalizado correctamente")
    print("========================================")