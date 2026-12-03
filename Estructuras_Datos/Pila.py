class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None

    def __str__(self):
        return str(self.valor)

class Pila:
    def __init__(self):
        self.top = None
        self.bottom = None
        self.height = 0

    # Modificar
    def push(self, valor):
        nodo = Nodo(valor)

        if self.is_empty():
            self.top = self.bottom = nodo
        else:
            nodo.siguiente = self.top
            self.top = nodo

        self.height += 1

    def pop(self):
        if self.is_empty():
            return None

        nodo = self.top
        self.top = self.top.siguiente
        nodo.siguiente = None
        self.height -= 1

        return nodo.valor

    def clear(self):
        self.top = None
        self.bottom = None
        self.height = 0

    # Consulta
    def buscar(self, valor):
        actual = self.top
        while actual is not None:
            if actual.valor == valor:
                return actual.valor
            else:
                actual = actual.siguiente
        return None

    def buscar_nodo(self, valor):
        actual = self.top
        while actual is not None:
            if actual.valor == valor:
                return actual
            else:
                actual = actual.siguiente
        return None

    def peek(self):
        if isinstance(self.top, Nodo):
            return self.top.valor
        return None

    def buttom(self):
        if isinstance(self.bottom, Nodo):
            return self.bottom.valor
        return None

    def is_empty(self):
        return self.height == 0

    def size(self):
        return self.height

    # Mostrar
    def mostrar_adelante(self):
        actual = self.top
        while actual is not None:
            print(actual.valor, end =' -> ')
            actual = actual.siguiente
        print('None')

    # Extra
    def __str__(self):
        return self.top