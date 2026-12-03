from Settings.Cad import Cad

class Cancion:
    def __init__(self, datos, histo_update):
        self.id, self.nombre, self.artista, self.album, self.genero, self.duracion = datos
        self.id = int(self.id)
        self.duracion = int(self.duracion)
        self.running = False
        self.histo_update = histo_update

    def run(self):
        if not self.running:
            self.histo_update(self)

        self.running = True

    def pause(self):
        self.running = False

    def click(self):
        if not self.running:
            self.histo_update(self)

        self.running = not self.running
        return self.running

    def is_active(self):
        return self.running

    def get(self, orden):
        match orden:
            case Cad.id: return self.id
            case Cad.nombre: return self.nombre
            case Cad.artista: return self.artista
            case Cad.album: return self.album
            case Cad.genero: return self.genero
            case Cad.duracion: return self.duracion
        return None

    def __eq__(self, cancion):
        if not isinstance(cancion, Cancion): return False
        if self.id != cancion.id: return False
        if self.nombre != cancion.nombre: return False
        if self.artista != cancion.artista: return False
        if self.album != cancion.album: return False
        if self.genero != cancion.genero: return False
        if self.duracion != cancion.duracion: return False
        return True

    def str_complete(self):
        return (f"ID: {self.id}\nNombre: {self.nombre}\nArtista: {self.artista}"
                f"\nAlbum: {self.album}\nGenero: {self.genero}\nDuración {self.duracion}")

    def __str__(self):
        return self.nombre