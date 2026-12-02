from Estructuras_Datos.Settings import Cad

class Nodo:
    def __init__(self, id, nombre, artista, album, genero, duracion):
        self.datos = {
            Cad.id: int(id),
            Cad.nombre: nombre,
            Cad.artista: artista,
            Cad.album: album,
            Cad.genero: genero,
            Cad.duracion: int(duracion)
        }
        self.anterior = None
        self.siguiente = None

    def comparar(self, nodo):
        return self.datos == nodo.datos

    def str_nombre(self):
        return f"{self.datos[Cad.nombre]}"

    def reproduccion(self):
        return (f"Reproduciendo: ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

    def __str__(self):
        return (f"ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")


class Deque:
    def __init__ (self):
        self.head = None
        self.tail = None
        self.cantidad = 0

    def buscar(self, cancion):
        aux = self.head

        while aux != None:
            if aux.comparar(cancion) == True:
                return aux

            aux = aux.siguiente

        return None

    def obtener(self, indice):
        if indice < 0 or indice >= self.cantidad:
            return None

        aux = self.head

        for i in range(indice):
            aux = aux.siguiente

        return aux

    def enqueue_front(self, nodo):

        # Verificar si el nodo contiene datos de una canción
        if hasattr(nodo, "datos"):
            nuevo = Nodo(
                nodo.datos[Cad.id],
                nodo.datos[Cad.nombre],
                nodo.datos[Cad.artista],
                nodo.datos[Cad.album],
                nodo.datos[Cad.genero],
                nodo.datos[Cad.duracion]
            )
        else:
            nuevo = Nodo(*nodo)

        if self.head is None:
            self.head = self.tail = nuevo
            self.cantidad += 1
        else:
            nuevo.siguiente = self.head
            self.head.anterior = nuevo
            self.head = nuevo
            self.cantidad += 1

    def enqueue(self, nodo):

        if hasattr(nodo, "datos"):
            nuevo = Nodo(
                nodo.datos[Cad.id],
                nodo.datos[Cad.nombre],
                nodo.datos[Cad.artista],
                nodo.datos[Cad.album],
                nodo.datos[Cad.genero],
                nodo.datos[Cad.duracion]
            )
        else:
            nuevo = Nodo(*nodo)

        if self.head is None:
            self.head = self.tail = nuevo
            self.cantidad += 1
        else:
            nuevo.anterior = self.tail
            self.tail.siguiente = nuevo
            self.tail = nuevo
            self.cantidad += 1


    def eliminar(self, nodo):

        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.head = nodo.siguiente

        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.tail = nodo.anterior

        self.cantidad -= 1

    def eleminar_inicio(self):

        if self.head is None:
            print("No hay canciones guardadas en la cola de canciones")
            return

        if self.head == self.tail:
            self.head = None
            self.tail = None
            print("Eliminado")
            self.cantidad -= 1
            return

        anterior = self.head
        self.head = self.head.siguiente
        self.head.anterior = None
        anterior.siguiente = None
        self.cantidad -= 1

        print("Eliminado")

    def eleminar_final(self):

        if self.tail is None:
            print("No hay canciones guardadas en la cola de canciones")
            return

        if self.head == self.tail:
            self.head = None
            self.tail = None
            print("Eliminado")
            self.cantidad -= 1
            return

        anterior = self.tail
        self.tail = self.tail.anterior
        self.tail.siguiente = None
        anterior.anterior = None
        self.cantidad -= 1

        print("Eliminado")

    def front(self):

        if self.head == None:
            print("No hay canciones guardadas en la cola de canciones")
            return

        return self.head

    def rear(self):

        if self.tail == None:
            print("No hay canciones guardadas en la cola de canciones")
            return

        return self.tail

    def is_empty(self):
        if self.head == None:
            return True
        else:
            return False

    def size(self):
        return self.cantidad

    def mostrar_adelante(self):
        actual = self.head
        while actual is not None:
            print(actual.datos, end =' <-> ')
            actual = actual.siguiente
        print('None')

    def mostrar_atras(self):
        actual = self.tail
        while actual is not None:
            print(actual.datos, end =' <-> ')
            actual = actual.anterior
        print('None')