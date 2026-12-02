from Estructuras_Datos.Settings import Cad

class Nodo:
    def __init__(self, id, nombre, artista, album, genero, duracion):
        self.datos = {
            Cad.id: int(id),
            Cad.nombre: nombre,
            Cad.artista: artista,
            Cad.album: album,
            Cad.genero: genero,
            Cad.duracion: int(duracion)
        }
        self.anterior = None
        self.siguiente = None

    def comparar(self, nodo):
        return self.datos == nodo.datos

    def str_nombre(self):
        return f"{self.datos[Cad.nombre]}"

    def str_reproduccion(self):
        return (f"Reproduciendo: ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

    def __str__(self):
        return (f"ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

class ListaDobleCircular:
    def __init__ (self):
        self.head = None
        self.tail = None

    def agregar_inicio(self, datos):
        self.agregar_inicio_funcion(Nodo(*datos))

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
        self.agregar_final_funcion(Nodo(*datos))
    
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
                print(actual.str_nombre(), end =' <-> ')
                actual = actual.siguiente
                if actual == self.head:
                    break
            print(self.head.str_nombre())
        else:
            print('None')

    def mostrar_atras(self):
        if self.tail is not None:
            actual = self.tail
            while True:
                print(actual.str_nombre(), end =' <-> ')
                actual = actual.anterior
                if actual == self.tail:
                    break
            print(self.tail.str_nombre())
        else:
            print('None')

    def mostrar_cancion(self):
        if self.head is not None:
            actual = self.head
            while True:

                print(actual.str_reproduccion())
                actual = actual.siguiente
                if actual == self.head:
                    break
                print()
            print()
        else:
            print('None')

    def eliminar(self, datos):
        nodo = Nodo(*datos)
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
                if actual.comparar(Nodo(*datos)):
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
