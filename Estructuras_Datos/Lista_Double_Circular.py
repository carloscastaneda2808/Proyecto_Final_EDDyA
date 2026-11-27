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

class ListaDobleCircular:
    def __init__ (self):
        self.head = None
        self.tail = None

    def agregar_inicio(self, nodo):
        nuevo = nodo
        if self.head is None:
            self.head = self.tail = nuevo
            nuevo.siguiente = nuevo
            nuevo.anterior = nuevo
        else:
            nuevo.siguiente = self.head
            nuevo.anterior = self.tail

            self.head.anterior = nuevo
            self.tail.siguiente = nuevo

            self.head = nuevo
    
    def agregar_final(self, nodo):
        nuevo = nodo
        if self.head is None:
            self.head = self.tail = nuevo
            nuevo.siguiente = nuevo
            nuevo.anterior = nuevo
        else:
            nuevo.siguiente = self.head
            nuevo.anterior = self.tail

            self.head.anterior = nuevo
            self.tail.siguiente = nuevo

            self.tail = nuevo

    def mostrar_adelante(self):
        if self.head is not None:
            actual = self.head
            while True:
                print(actual.dato, end =' <-> ')
                actual = actual.siguiente
                if actual == self.head:
                    break
            print(self.head.dato)
        else:
            print('None')

    def mostrar_atras(self):
        if self.tail is not None:
            actual = self.tail
            while True:
                print(actual.dato, end =' <-> ')
                actual = actual.anterior
                if actual == self.tail:
                    break
            print(self.tail.dato)
        else:
            print('None')

    def eliminar(self, nodo):
        if nodo.siguiente == nodo:
            self.head = self.tail = None
            
        else:
            if nodo != self.head:
                nodo.anterior.siguiente = nodo.siguiente
                
            else:
                self.head = nodo.siguiente
                self.head.anterior = self.tail

            if nodo != self.tail:
                nodo.siguiente.anterior = nodo.anterior
            else:
                self.tail = nodo.anterior
                self.tail.siguiente = self.head