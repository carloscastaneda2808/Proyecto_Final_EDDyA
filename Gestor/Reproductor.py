from Estructuras_Datos.Lista_Double_Enlazada import ListaDoble
from Estructuras_Datos.DobleCola import DobleCola
from Estructuras_Datos.Pila import Pila

class Reproductor:

    def __init__(self):
        self.playlist = None
        self.cancion_actual = None

        self.repetir = False
        self.cola = DobleCola()
        self.historial = Pila

    def cambiar_playlist(self, playlist):
        self.playlist = playlist
        self.cancion_actual = None

    def reproducir(self):
        pass

    def siguiente(self):
        pass

    def anterior(self):
        pass

    def seleccionar(self):
        pass

    def consultar(self):
        return self.cancion_actual

    def aleatorio(self):
        pass
