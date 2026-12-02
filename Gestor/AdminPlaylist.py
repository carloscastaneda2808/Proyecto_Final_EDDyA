from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular
from Estructuras_Datos.Dicc import Dicc

class AdminPlaylist:

    def __init__(self):
        self.playlists = ListaDobleCircular()
        self.playlist_actual = None

    def crear(self, nombre):
        self.playlists.agregar_inicio(Dicc(nombre, ListaDobleCircular()))
        pass

    def eliminar(self, nombre):
        self.playlist.eliminar
        pass

    def buscar(self, nombre):
        pass

    def seleccionar(self, nombre):
        pass