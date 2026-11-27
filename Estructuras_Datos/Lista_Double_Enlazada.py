class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None

class ListaDoble:
    def __init__ (self):
        self.head = None
        self.tail = None

    def agregar_inicio(self, nodo):
        nuevo = nodo
        if self.head is None:
            self.head = self.tail = nuevo
        else:
            nuevo.siguiente = self.head
            self.head.anterior = nuevo
            self.head = nuevo
    
    def agregar_final(self, nodo):
        nuevo = nodo
        if self.head is None:
            self.head = self.tail = nuevo
        else:
            nuevo.anterior = self.tail
            self.tail.siguiente = nuevo
            self.tail = nuevo

    def eliminar(self, nodo):
        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.head = nodo.siguiente

        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.tail = nodo.anterior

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