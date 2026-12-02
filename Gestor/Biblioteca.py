from Estructuras_Datos.Arbol_Binario import ArbolBinario
from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular
from Gestor.Cancion import Cad


class Biblioteca:

    def __init__(self, canciones):
        self.arboles = ListaDobleCircular()

        self.arboles.agregar_final(ArbolBinario(Cad.id))
        self.arboles.agregar_final(ArbolBinario(Cad.nombre))
        self.arboles.agregar_final(ArbolBinario(Cad.artista))
        self.arboles.agregar_final(ArbolBinario(Cad.album))
        self.arboles.agregar_final(ArbolBinario(Cad.genero))
        self.arboles.agregar_final(ArbolBinario(Cad.duracion))

        for cancion in canciones:
            for i in range(self.arboles.size()):
                self.arboles.get(i).insertar(cancion)

    def buscar(self, orden, dato):
        return self.arboles.get(orden).buscar(dato)

    def ordenar(self, orden):
        pass

    def mostrar(self):
        return self.arboles.get(Cad.id).preorden()
