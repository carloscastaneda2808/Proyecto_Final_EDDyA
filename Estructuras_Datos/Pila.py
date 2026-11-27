class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.next = None

class ListaEnlazada:
    def __init__(self):
        self.head = None
        self.tail = None
        self.n = 0

class Pila:
    def __init__(self, *valor):
        self.nodo = Nodo(valor)
        self.lista = ListaEnlazada()

    def empty(self):
        return Pila()

    def push(self, x):
        self.nodo.next = Nodo(x)
        self.lista.n += 1

    def pop(self):
        aux1 = self.nodo
        
        while True:
            if not aux1.next:
                break
            else:
                aux1 = aux1.next



        self.lista.n -= 1
        return aux1

    def pop1(self):
        if not self.nodo.next:
            self.nodo = None
            return self.nodo.dato

        aux = self.nodo

        while True:
            if aux.next:
                if not aux.next.next:
                    break

            aux = aux.next

        aux.next = None
        return aux.next.dato
                

    def top(self):
        aux = self.nodo
        while True:
            if not aux.next:
                break
            else:
                aux = aux.next
        return self.aux.dato

    def is_empty(self):
        if self.lista.n == 0:
            return True
    
    def size(self, index = 0):

        try:
            self.valor[index]
            return self.size(index + 1)
        
        except IndexError:
            return index


