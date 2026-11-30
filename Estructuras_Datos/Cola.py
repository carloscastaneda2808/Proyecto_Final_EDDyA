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

    def reproduccion(self):
        return (f"Reproduciendo: ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

    def __str__(self):
        return (f"ID: {self.datos[Cad.id]}\nNombre: {self.datos[Cad.nombre]}\nArtista: {self.datos[Cad.artista]}"
                f"\nAlbum: {self.datos[Cad.album]}\nGenero: {self.datos[Cad.genero]}\nDuración {self.datos[Cad.duracion]}")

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
            valor = self.valor[index]
            return self.size(index + 1)

        except IndexError:
            return index

    def second(self):
        if self.size() > 1:
            return self.valor[1]
        return None