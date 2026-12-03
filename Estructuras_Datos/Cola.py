class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.anterior = None
        self.siguiente = None

    def __str__(self):
        return str(self.valor)

class Cola:
    def __init__(self):
        self.head = None
        self.tail = None
        self.cantidad = 0

    # Modificar
    def enqueue(self, valor):
        nodo = Nodo(valor)
        if self.head is None:
            self.head = self.tail = nodo
        else:
            nodo.anterior = self.tail
            self.tail.siguiente = nodo
            self.tail = nodo
        self.cantidad += 1

    def dequeue(self):
        if self.is_empty():
            return None

        if self.head == self.tail:
            nodo = self.head
            self.head = self.tail = None
            self.cantidad = 0
            return nodo.valor

        nodo = self.head
        self.head = self.head.siguiente
        self.head.anterior = None
        self.cantidad -= 1
        return nodo.valor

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

    def front(self):
        return self.head.valor

    def rear(self):
        return self.tail.valor

    def is_empty(self):
        return self.cantidad == 0

    def size(self):
        return self.cantidad

    # Mostrar
    def mostrar_adelante(self):
        actual = self.head
        while actual is not None:
            print(actual.valor, end =' -> ')
            actual = actual.siguiente
        print('None')

    def mostrar_atras(self):
        actual = self.tail
        while actual is not None:
            print(actual.valor, end =' -> ')
            actual = actual.anterior
        print('None')

    # Extra
    def __str__(self):
        return self.head