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
        self.siguiente = None

    def str_nombre(self):
        return f"{self.datos[Cad.nombre]}"

    def __str__(self):
        return (f"ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

"""
Logica
parametro tuple -> Función -> return diccionario
parametro varios -> Nodo -> Diccionario
"""

class Pila:
    def __init__(self):
        self.top = None
        self.height = 0

    def print(self):
        actual = self.top
        while actual is not None:
            print(f"{actual}\n")
            actual = actual.siguiente

    def push(self, datos):
        nodo = Nodo(*datos)

        if self.height == 0:
            self.top = nodo
        else:
            nodo.siguiente = self.top
            self.top = nodo

        self.height += 1

    def pop(self):
        if self.height == 0:
            return None

        actual = self.top
        self.top = self.top.siguiente
        actual.siguiente = None
        self.height -= 1

        return actual.datos

    def top_value(self):
        if self.height == 0:
            return None

        return self.top.datos

    def is_empty(self):
        return self.height == 0

    def size(self):
        return self.height

    def empty(self):
        self.top = None
        self.height = 0
