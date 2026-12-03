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
        self.peon = None
    # Modificar
    def agregar_inicio(self, valor):
        nodo = Nodo(valor)

        if self.head is None:
            self.head = self.tail = nodo
            nodo.siguiente = nodo
            nodo.anterior = nodo
            self.peon = nodo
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
            self.peon = nodo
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

        if nodo == self.peon:
            self.peon = None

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
        self.peon = None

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
        if isinstance(self.head, Nodo):
            return self.head.valor
        return None

    def last(self):
        if isinstance(self.tail, Nodo):
            return self.tail.valor
        return None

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

    # Peon
    def get_peon(self):
        if isinstance(self.peon, Nodo):
            return self.peon.valor
        return None

    def siguiente_peon(self, repet):
        if not isinstance(self.peon, Nodo):
            return None
        if self.peon == self.tail and not repet:
            return None

        self.peon = self.peon.siguiente
        return self.peon.valor

    def anterior_peon(self, repet):
        if not isinstance(self.peon, Nodo):
            return None
        if self.peon == self.head and not repet:
            return None

        self.peon = self.peon.anterior
        return self.peon.valor

    def cambiar_peon(self, valor):
        nodo = self.buscar_nodo(valor)

        if nodo is None:
            return None

        self.peon = nodo
        return self.peon

    # Extra
    def __str__(self):
        return self.head
