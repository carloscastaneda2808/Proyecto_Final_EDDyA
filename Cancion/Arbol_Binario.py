from Cancion.Cancion import Cancion
from Estructuras_Datos.Cola import Cola
from Estructuras_Datos.Lista_Double_Enlazada import ListaDoble
from Cancion.Settings import Cad
from Cancion.SQL import SQL

class Nodo:
    def __init__(self, cancion):
        self.cancion = cancion
        self.izquierdo = None
        self.derecho = None

    def __str__(self):
        return str(self.cancion)

class ArbolBinario:
    def __init__(self, orden=Cad.id):
        self.raiz = None
        self.orden = orden
        self.sql = SQL()

    # Modificar
    def insertar(self, cancion):
        nodo = Nodo(cancion)
        antes = self.contar_nodos()

        if self.raiz is None:
            self.raiz = nodo
        else:
            self.insertar_recursivo(nodo, self.raiz)

        return antes < self.contar_nodos()

    def insertar_recursivo(self, nodo, raiz):
        if raiz is None:
            return nodo

        if nodo.cancion.get(self.orden) < raiz.cancion.get(self.orden):
            raiz.izquierdo = self.insertar_recursivo(nodo, raiz.izquierdo)
        else:
            raiz.derecho = self.insertar_recursivo(nodo, raiz.derecho)

        return raiz

    def insertar_sql(self, cancion):
        if self.insertar(cancion):
            self.sql.insertar(cancion)

    # Consultar
    def contar_nodos(self):
        return self.contar_nodos_recursiva(self.raiz)

    def contar_nodos_recursiva(self, raiz):
        if raiz is None:
            return 0

        return (1
                + self.contar_nodos_recursiva(raiz.izquierdo)
                + self.contar_nodos_recursiva(raiz.derecho))

    def altura(self):
        return self.altura_recursiva(self.raiz)

    def altura_recursiva(self, raiz) -> int:
        if raiz is None:
            return -1

        return 1 + max(
            self.altura_recursiva(raiz.izquierdo),
            self.altura_recursiva(raiz.derecho)
        )

    def buscar(self, dato):
        if self.orden == Cad.id or self.orden == Cad.duracion:
            dato = int(dato)

        raiz = self.raiz
        canciones = ListaDoble()

        while raiz is not None:
            raiz = self.buscar_recursivo(dato, raiz)
            if raiz is not None:
                canciones.insertar_final(raiz.cancion)
                raiz = raiz.derecho

        return canciones

    def buscar_recursivo(self, dato, raiz):
        if raiz is None:
            return None

        if dato == raiz.cancion.get(dato):
            return raiz
        elif dato < raiz.cancion.get(dato):
            return self.buscar_recursivo(dato, raiz.izquierdo)
        else:
            return self.buscar_recursivo(dato, raiz.derecho)

    def esta_vacio(self):
        return self.raiz is None

    # Mostrar
    def preorden(self):
        self.preorden_recursivo(self.raiz)

    def preorden_recursivo(self, raiz):
        if raiz is not None:
            print(f"{raiz}\n")
            self.preorden_recursivo(raiz.izquierdo)
            self.preorden_recursivo(raiz.derecho)

    def inorden(self):
        self.inorden_recursivo(self.raiz)

    def inorden_recursivo(self, raiz):
        if raiz is not None:
            self.inorden_recursivo(raiz.izquierdo)
            print(f"{raiz}\n")
            self.inorden_recursivo(raiz.derecho)

    def postorden(self):
        self.postorden_recursivo(self.raiz)

    def postorden_recursivo(self, raiz):
        if raiz is not None:
            self.postorden_recursivo(raiz.izquierdo)
            self.postorden_recursivo(raiz.derecho)
            print(f"{raiz}\n")

    def recorrido_por_niveles(self):
        cola = Cola()
        if self.raiz is None:
            return

        cola.enqueue(self.raiz)

        while not cola.is_empty():

            actual = cola.dequeue()
            print(actual)

            if actual.izquierdo is not None:
                cola.enqueue(actual.izquierdo)

            if actual.derecho is not None:
                cola.enqueue(actual.derecho)

    # Extra
    def __eq__(self, arbol):
        if not isinstance(arbol, ArbolBinario): return False
        if self.orden != arbol.orden: return False
        return True

    def __str__(self):
        return self.orden