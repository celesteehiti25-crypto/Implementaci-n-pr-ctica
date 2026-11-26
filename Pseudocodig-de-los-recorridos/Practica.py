from collections import deque

# Clase para crear los nodos del árbol
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


# RECORRIDO PREORDEN
# Raíz - Izquierda - Derecha
def preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=" ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)


# RECORRIDO INORDEN
# Izquierda - Raíz - Derecha
def inorden(nodo):
    if nodo is not None:
        inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        inorden(nodo.derecho)


# RECORRIDO POSTORDEN
# Izquierda - Derecha - Raíz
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


# PROGRAMA PRINCIPAL
if __name__ == "__main__":

    # Construcción del árbol binario
    raiz = Nodo(50)

    raiz.izquierdo = Nodo(30)
    raiz.derecho = Nodo(70)

    raiz.izquierdo.izquierdo = Nodo(20)
    raiz.izquierdo.derecho = Nodo(40)

    raiz.derecho.izquierdo = Nodo(60)
    raiz.derecho.derecho = Nodo(80)

    # Mostrar todos los recorridos
    print("====================================")
    print(" RECORRIDOS DEL ARBOL BINARIO")
    print("====================================")

    print("\nRecorrido Preorden:")
    preorden(raiz)

    print("\n------------------------------------")

    print("Recorrido Inorden:")
    inorden(raiz)

    print("\n------------------------------------")

    print("Recorrido Postorden:")
    postorden(raiz)

    print("\n------------------------------------")

    print("Recorrido Por Niveles:")
    por_niveles(raiz)

    print("\n====================================")
    print("Recorridos finalizados correctamente")
    print("====================================")