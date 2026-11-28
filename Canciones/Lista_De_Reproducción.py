from Canciones.Arbol_Binario import ArbolBinario
from Arbol_Binario import ArbolBinario
from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular
from Estructuras_Datos.Settings import Cad

class listaDeReproduccion:
    def __init__(self, Nodo = None):

        self.arbol = ArbolBinario()
        self.listaCancion = ListaDobleCircular()

        if Nodo != None:
            self.listaCancion.agregar_final(Nodo)

    def agregar_cancion(self, Nodo):

        self.listaCancion.agregar_final(Nodo)

    def eleminar_cancion(self, Nodo):

        self.listaCancion.eliminar(Nodo)

    def mostrar_cancion(self):
        self.listaCancion.mostrar_adelante()

    def reproducir_cancion(self, dato):
        if self.arbol.orden == Cad.id or self.arbol.orden == Cad.duracion:
            dato = int(dato)

