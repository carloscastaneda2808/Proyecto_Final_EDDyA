from Estructuras_Datos.Settings import Cad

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
        self.siguiente = None
        self.anterior = None

    def str_nombre(self):
        return f"{self.datos[Cad.nombre]}"

    def reproduccion(self):
        return (f"Reproduciendo: ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

    def __str__(self):
        return (f"ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")


class ConjuntoDinamico:
    def __init__ (self):
        self.head = None
        self.tail = None
        self.cantidad = 0

    def pertenece(self, id):

        if self.head == None:
            return False

        temp = self.head

        while True:

            if temp == None:
                return False

            elif  temp.datos[Cad.id] == id:
                return True

            temp = temp.siguiente

    def insertar_inicio(self, datos):
        self.insertar_inicio_funcion(Nodo(*datos))

    def insertar_inicio_funcion(self, nodo):

        nuevo = nodo

        if self.pertenece(nodo.datos[Cad.id]) == True:
            print("Esta canción ya esta guardada en la Lista de favoritos")
            return

        if self.head is None:
            self.head = self.tail = nuevo
            self.cantidad += 1
        else:
            nuevo.siguiente = self.head
            self.head.anterior = nuevo
            self.head = nuevo
            self.cantidad += 1

        print("La canción se añadió a la Lista de favoritos")

    def insertar_final(self, nodo):

        nuevo = nodo

        if self.pertenece(nodo.datos[Cad.id]) == True:
            print("Esta canción ya esta guardada en la Lista de favoritos")
            return

        if self.head is None:
            self.head = self.tail = nuevo
            self.cantidad += 1
        else:
            nuevo.anterior = self.tail
            self.tail.siguiente = nuevo
            self.tail = nuevo
            self.cantidad += 1

        print("La canción se añadió a la Lista de favoritos")


    def eliminar(self, nodo):
        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.head = nodo.siguiente

        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.tail = nodo.anterior

    def eleminar_inicio(self):

        if self.head is None:
            print("No hay canciones guardadas en la Lista de favoritos")
            return

        if self.head == self.tail:
            self.head = None
            self.tail = None
            print("Eliminado")
            self.cantidad += 1
            return

        anterior = self.head
        self.head = self.head.siguiente
        self.head.anterior = None
        anterior.siguiente = None
        self.cantidad -= 1

        print("Eliminado")

    def eleminar_final(self):

        if self.tail is None:
            print("No hay canciones guardadas en la Lista de favoritos")
            return

        if self.head == self.tail:
            self.head = None
            self.tail = None
            print("Eliminado")
            self.cantidad += 1
            return

        anterior = self.tail
        self.tail = self.tail.anterior
        self.tail.siguiente = None
        anterior.anterior = None
        self.cantidad -= 1

        print("Eliminado")

    def buscar_existe(self, id):
        if self.head == None:
            print("No hay canciones guardadas en la Lista de favoritos")
            return False

        cancion = self.head

        while True:

            if cancion == None:
                return False

            elif  cancion.datos[Cad.id] == id:
                print("Esta canción ya esta guardada en la Lista de favoritos")
                return True

            cancion = cancion.siguiente


    def obtener_inicio(self):

        if self.head == None:
            print("No hay canciones guardadas en la cola de canciones")
            return

        return self.head

    def obtener_final(self):

        if self.tail == None:
            print("No hay canciones guardadas en la cola de canciones")
            return

        return self.tail

    def esta_vacia(self):
        if self.head == None:
            return True
        else:
            return False

    def longitud(self):
        return self.cantidad

    def mostrar_adelante(self):
        actual = self.head
        while actual is not None:
            print(actual.dato, end =' <-> ')
            actual = actual.siguiente
        print('None')

    def mostrar_atras(self):
        actual = self.tail
        while actual is not None:
            print(actual.dato, end =' <-> ')
            actual = actual.anterior
        print('None')