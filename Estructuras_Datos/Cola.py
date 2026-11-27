class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.next = None

class ListaEnlazada:
    def __init__(self):
        self.head = None
        self.tail = None
        self.n = 0

class Cola:
    def __init__(self, *valor):
        if not valor:
            self.valor = []
        else:
            self.valor = list(valor)

    def empty(self):
        return Cola()

    def enqueue(self, x):
        self.valor += [x]

    def dequeue(self):
        x = self.front()
        self.valor -= x
        return x

    def front(self):
        return self.valor[0]

    def is_empty(self):
        if self.valor:
            return True
        else:
            return False

    def size(self, index = 0):
        try:
            self.valor[index]
            return self.size(index + 1)

        except IndexError:
            return index

    def second(self):
        if self.size > 1:
            return self.valor[1]
        return None