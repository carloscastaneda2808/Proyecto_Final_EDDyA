class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaCircular:
    def __init__(self):
        self.head = None
        self.tail = None

    def agregar_final(self, nodo):
        nuevo = nodo
        if self.head is None:
            self.head = self.tail = nuevo
            nodo.siguiente = nodo
        else:
            self.tail.siguiente = nuevo
            nuevo.siguiente = self.head
            self.tail = nuevo
            

    def agregar_inicio(self, nodo):
        nuevo = nodo
        if self.head is None:
            self.head = self.tail = nuevo
            nodo.siguiente = nodo
        else:
            nuevo.siguiente = self.head
            self.head = nuevo
            self.tail.siguiente = nuevo


    def mostrar(self):
        if self.head is not None:
            actual = self.head
            while True:
                print(actual.dato, end =' -> ')
                actual = actual.siguiente
                if actual == self.head :
                    break
            print(self.head.dato)
        else:
            print("None")

    def eliminar(self, nodo):
        if self.head is not None:
            if self.head == self.tail:
                self.head = self.tail = None

            elif nodo == nodo.siguiente.siguiente:
                self.head = self.tail = nodo.siguiente
                nodo.siguiente.siguiente = nodo.siguiente

            else:
                actual = nodo
                while True:
                    if actual.siguiente == nodo:
                        break
                    else:
                        actual = actual.siguiente

                actual.siguiente = nodo.siguiente

                if nodo == self.head:
                    self.head = nodo.siguiente

                if nodo == self.tail:
                    self.tail = actual
                