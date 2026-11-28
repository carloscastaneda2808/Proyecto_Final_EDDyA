from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular

class listaDeReproduccion:
    def __init__(self, Nodo = None):

        self.listaCancion = ListaDobleCircular()

        if Nodo != None:
            self.listaCancion.agregar_final(Nodo)

    def agregar_cancion(self, Nodo):

        self.listaCancion.agregar_final(Nodo)

    def eleminar_cancion(self, Nodo):

        self.listaCancion.eliminar(Nodo)

    def mostrar_cancion(self):
        self.listaCancion.mostrar_adelante()