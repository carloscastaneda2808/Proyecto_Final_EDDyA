from Estructuras_Datos.Settings import Cad

class Nodo:
    def __init__(self, cancion):
        self.cancion = cancion
        self.siguiente = None
        self.anterior = None

    def comparar(self, otroCancion):
        return self.cancion.id == otroCancion.cancion.id

    def __str__(self):
        return str(self.cancion)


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

            if temp.cancion == None:
                return False

            elif  temp.cancion.id == id:
                return True

            temp = temp.siguiente

    def insertar_inicio(self, nodo):
        if self.pertenece(nodo.id) == True:
            print("Esta canción ya esta guardada en la Lista de favoritos")
            return

        nuevo = Nodo(nodo)
        if self.head is None:
            self.head = self.tail = nuevo
            self.cantidad += 1
        else:
            nuevo.siguiente = self.head
            self.head.anterior = nuevo
            self.head = nuevo
            self.cantidad += 1

        print("La canción se añadió a la Cola de reproducción")

    def insertar_final(self, nodo):

        if self.pertenece(nodo.id) == True:
            print("Esta canción ya esta guardada en la Lista de favoritos")
            return

        nuevo = Nodo(nodo)
        if self.head is None:
            self.head = self.tail = nuevo
            self.cantidad += 1
        else:
            nuevo.anterior = self.tail
            self.tail.siguiente = nuevo
            self.tail = nuevo
            self.cantidad += 1

        print("La canción se añadió a la Cola de reproducción")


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
            return

        cancion = self.head

        while True:

            if cancion == None:
                return False

            elif  cancion.datos.id == id:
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