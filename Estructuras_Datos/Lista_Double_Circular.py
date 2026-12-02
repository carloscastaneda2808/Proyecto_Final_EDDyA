class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None
        self.anterior = None

    def __str__(self):
        return str(self.valor)

class ListaDobleCircular:
    def __init__(self):
        self.head = None
        self.tail = None
        self.cantidad = 0

    # Modificar
    def agregar_inicio(self, valor):
        nodo = Nodo(valor)

        if self.head is None:
            self.head = self.tail = nodo
            nodo.siguiente = nodo
            nodo.anterior = nodo
        else:
            nodo.siguiente = self.head
            nodo.anterior = self.tail

            self.head.anterior = nodo
            self.tail.siguiente = nodo

            self.head = nodo

        self.cantidad += 1

    def agregar_final(self, valor):
        nodo = Nodo(valor)

        if self.head is None:
            self.head = self.tail = nodo
            nodo.siguiente = nodo
            nodo.anterior = nodo
        else:
            nodo.anterior = self.tail
            nodo.siguiente = self.head

            self.tail.siguiente = nodo
            self.head.anterior = nodo

            self.tail = nodo

        self.cantidad += 1

    def eliminar(self, valor):
        nodo = self.buscar_nodo(valor)

        if nodo is None:
            return None

        if self.head == self.tail:
            self.head = self.tail = None
        else:
            nodo.anterior.siguiente = nodo.siguiente
            nodo.siguiente.anterior = nodo.anterior

            if nodo == self.head:
                self.head = nodo.siguiente

            if nodo == self.tail:
                self.tail = nodo.anterior

        nodo.anterior = None
        nodo.siguiente = None

        self.cantidad -= 1
        return nodo.valor

    def clear(self):
        self.head = None
        self.tail = None
        self.cantidad = 0

    # Consulta
    def buscar(self, valor):
        actual = self.head

        if actual is not None:
            while True:
                if actual.valor == valor:
                    return actual.valor

                actual = actual.siguiente

                if actual == self.head:
                    break

        return None

    def buscar_nodo(self, valor):
        actual = self.head

        if actual is not None:
            while True:
                if actual.valor == valor:
                    return actual

                actual = actual.siguiente

                if actual == self.head:
                    break

        return None

    def get(self, indice):
        if indice < 0 or indice >= self.cantidad:
            return None

        actual = self.head

        for i in range(indice):
            actual = actual.siguiente

        return actual.valor

    def first(self):
        return self.head

    def last(self):
        return self.tail

    def is_empty(self):
        return self.cantidad == 0

    def size(self):
        return self.cantidad

    # Mostrar
    def mostrar_adelante(self):
        actual = self.head

        if actual is not None:
            while True:
                print(actual.valor, end=' <-> ')
                actual = actual.siguiente

                if actual == self.head:
                    break

            print(self.head.valor)
        else:
            print('None')

    def mostrar_atras(self):
        actual = self.tail

        if actual is not None:
            while True:
                print(actual.valor, end=' <-> ')
                actual = actual.anterior

                if actual == self.tail:
                    break

            print(self.tail.valor)
        else:
            print('None')

    # Extra
    def __str__(self):
        return self.head
