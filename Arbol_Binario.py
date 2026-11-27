from Cola import Cola
from Settings import Cad
from SQL import SQL

class Nodo:
    # Los datos de la canción se guardan en un diccionario
    def __init__(self, id, nombre, artista, album, genero, duracion):
        self.datos = {
            Cad.id: int(id),
            Cad.nombre: nombre,
            Cad.artista: artista,
            Cad.album: album,
            Cad.genero: genero,
            Cad.duracion: int(duracion)
        }
        self.izquierdo = None
        self.derecho = None

    def __str__(self):
        return (f"ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

# Las funciones que se llamen recursivamente tiene una función para llamar una vez
# como "insertar()" y otra la cual se llama recursivamente como "_insertar()"

class ArbolBinario:
    # Cada arbol tiene un atributo llamado orden, el cual dicta que dato de
    # la canción determinara el orden
    def __init__(self, orden=Cad.id):
        self.raiz = None
        self.orden = orden
        self.sql = SQL()

    # Función para insertar una canción en un arbol, devuelve True si se insertó y False si no
    def insertar(self, datos):
        antes = self.contar_nodos()

        if self.raiz is None:
            self.raiz = Nodo(*datos)
        else:
            self._insertar(Nodo(*datos), self.raiz)

        return antes < self.contar_nodos()

    # Función que se llama recursivamente, no es necesario decir que dato se utilizara
    # para acomodar la canción, ya que se guarda dentro del arbol en self.orden.
    # Si la canción añadida cuenta con el mismo dato de orden que otra, se direcciona a la raiz derecha
    def _insertar(self, cancion, raiz):
        if raiz is None:
            return cancion

        if cancion.datos[self.orden] < raiz.datos[self.orden]:
            raiz.izquierdo = self._insertar(cancion, raiz.izquierdo)
        elif cancion.datos[self.orden] >= raiz.datos[self.orden]:
            raiz.derecho = self._insertar(cancion, raiz.derecho)

        return raiz

    # Esta función inserta una canción en el arbol y si da True se guarda en
    # la base de datos también
    def insertar_sql(self, datos):
        if self.insertar(datos):
            self.sql.insertar(*datos)

    def contar_nodos(self):
        return self._contar_nodos(self.raiz)

    def _contar_nodos(self, raiz):
        if raiz is None:
            return 0

        return (1
                + self._contar_nodos(raiz.izquierdo)
                + self._contar_nodos(raiz.derecho))

    def altura(self):
        return self._altura(self.raiz)

    def _altura(self, raiz):
        if raiz is None:
            return -1

        return 1 + max(
            self._altura(raiz.izquierdo),
            self._altura(raiz.derecho)
        )

    # Función para buscar una canción con un dato que llama a la función recursiva
    def buscar(self, dato):
        if self.orden == Cad.id or self.orden == Cad.duracion:
            dato = int(dato)

        raiz = self.raiz
        canciones = []

        while raiz is not None:
            raiz = self._buscar(dato, raiz)
            if raiz is not None:
                canciones.append(raiz)
                raiz = raiz.derecho

        return canciones

    # Función recursiva que devuelve true si el dato coincide con una canción, importante,
    # el tipo del dato debe ser igual al tipo de self.orden. Ejemplo: si se busca
    # una canción con id, se debe buscar en el arbol con self.orden de tipo id. Esto no
    # dara error porque se administrara en el menú.
    def _buscar(self, dato, raiz):
        if raiz is None:
            return None

        if dato == raiz.datos[self.orden]:
            return raiz
        elif dato < raiz.datos[self.orden]:
            return self._buscar(dato, raiz.izquierdo)
        else:
            return self._buscar(dato, raiz.derecho)

    def esta_vacio(self):
        return self.raiz is None

    def preorden(self):
        self._preorden(self.raiz)

    def _preorden(self, raiz):
        if raiz is not None:
            print(f"{raiz}\n")
            self._preorden(raiz.izquierdo)
            self._preorden(raiz.derecho)

    def inorden(self):
        self._inorden(self.raiz)

    def _inorden(self, raiz):
        if raiz is not None:
            self._inorden(raiz.izquierdo)
            print(f"{raiz}\n")
            self._inorden(raiz.derecho)

    def postorden(self):
        self._postorden(self.raiz)

    def _postorden(self, raiz):
        if raiz is not None:
            self._postorden(raiz.izquierdo)
            self._postorden(raiz.derecho)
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
