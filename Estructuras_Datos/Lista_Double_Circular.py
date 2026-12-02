from Estructuras_Datos.Settings import Cad

class Nodo:
    def __init__(self, cancion):
        self.cancion = cancion
        self.siguiente = None
        self.anterior = None

    def comparar(self, otroCancion):
        return self.cancion.id == otroCancion.cancion.id

    def __str__(self):
        return str(self.cancion)

class ListaDobleCircular:
    def __init__ (self):
        self.head = None
        self.tail = None

    def agregar_inicio(self, datos):
        self.agregar_inicio_funcion(Nodo(datos))

    def agregar_inicio_funcion(self, nodo):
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

    def agregar_final(self, datos):
        self.agregar_final_funcion(Nodo(datos))
    
    def agregar_final_funcion(self, nodo):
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
                print(actual.cancion.nombre, end=' <-> ')
                actual = actual.siguiente
                if actual == self.head:
                    break
            print(self.head.cancion.nombre)
        else:
            print('None')

    def mostrar_atras(self):
        if self.tail is not None:
            actual = self.tail
            while True:
                print(actual.cancion.nombre, end=' <-> ')
                actual = actual.anterior
                if actual == self.tail:
                    break
            print(self.tail.cancion.nombre)
        else:
            print('None')

    def eliminar(self, datos):

        if self.head is None:
            return False

        nodo = Nodo(datos)
        actual = self.head

        while True:
            if actual.comparar(nodo):
                self.eliminar_funcion(actual)
                return True

            actual = actual.siguiente

            if actual == self.head:
                break

        return False

    def eliminar_funcion(self, nodo):
        if self.head == self.tail:
            self.head = self.tail = None
            
        else:
            if not nodo.comparar(self.head):
                nodo.anterior.siguiente = nodo.siguiente
                
            else:
                self.head = nodo.siguiente
                self.head.anterior = self.tail

            if not nodo.comparar(self.tail):
                nodo.siguiente.anterior = nodo.anterior
            else:
                self.tail = nodo.anterior
                self.tail.siguiente = self.head

    def buscarCancion(self, datos):

        if self.head is not None:
            actual = self.head
            while True:
                if actual.comparar(Nodo(datos)):
                    return actual

                actual = actual.siguiente

                if actual == self.head:
                    break

        return None

    def pertenece(self, nodo):
        pert = False

        if self.head is not None:
            actual = self.head
            while True:
                if actual.comparar(nodo):
                    pert = True
                    break
                actual = actual.siguiente
                if actual == self.head:
                    break
        return pert
