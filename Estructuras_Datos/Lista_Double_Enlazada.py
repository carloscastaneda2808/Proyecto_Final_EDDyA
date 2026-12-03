class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None
        self.anterior = None

    def __str__(self):
        return str(self.valor)

class ListaDoble:
    def __init__ (self):
        self.head = None
        self.tail = None
        self.cantidad = 0

    # Modificar
    def agregar_inicio(self, valor):
        nodo = Nodo(valor)
        if self.head is None:
            self.head = self.tail = nodo
        else:
            nodo.siguiente = self.head
            self.head.anterior = nodo
            self.head = nodo
        self.cantidad += 1

    def agregar_final(self, valor):
        nodo = Nodo(valor)
        if self.head is None:
            self.head = self.tail = nodo
        else:
            nodo.anterior = self.tail
            self.tail.siguiente = nodo
            self.tail = nodo
        self.cantidad += 1

    def eliminar(self, valor):
        nodo = self.buscar_nodo(valor)
        if nodo is not None:
            if nodo.anterior is not None:
                nodo.anterior.siguiente = nodo.siguiente
            else:
                self.head = nodo.siguiente

            if nodo.siguiente is not None:
                nodo.siguiente.anterior = nodo.anterior
            else:
                self.tail = nodo.anterior

            self.cantidad -= 1
            return nodo.valor
        return None

    def clear(self):
        self.head = None
        self.tail = None
        self.cantidad = 0

    # Consulta
    def buscar(self, valor):
        actual = self.head
        while actual is not None:
            if actual.valor == valor:
                return actual.valor
            else:
                actual = actual.siguiente
        return None

    def buscar_nodo(self, valor):
        actual = self.head
        while actual is not None:
            if actual.valor == valor:
                return actual
            else:
                actual = actual.siguiente
        return None

    def get(self, indice):
        if indice < 0 or indice >= self.cantidad:
            return None

        actual = self.head

        for i in range(indice):
            actual = actual.siguiente

        return actual.valor

    def first(self):
        return self.head.valor

    def last(self):
        return self.tail.valor

    def is_empty(self):
        return self.cantidad == 0

    def size(self):
        return self.cantidad

    # Mostrar
    def mostrar_adelante(self):
        actual = self.head
        while actual is not None:
            print(actual.valor, end =' <-> ')
            actual = actual.siguiente
        print('None')

    def mostrar_atras(self):
        actual = self.tail
        while actual is not None:
            print(actual.valor, end =' <-> ')
            actual = actual.anterior
        print('None')

    # Extra
    def __str__(self):
        return self.head