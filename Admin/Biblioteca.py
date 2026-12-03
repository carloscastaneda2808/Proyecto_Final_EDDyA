from Settings.Cad import Cad

from Estructuras_Datos.Arbol_Binario import ArbolBinario
from Estructuras_Datos.Lista_Double_Enlazada import ListaDoble

from Admin.Cancion import Cancion

class Biblioteca:

    def __init__(self, get_input, verificar, clear, canciones, histo_update):
        # Setup
        self.get_input = get_input
        self.verificar = verificar
        self.clear = clear
        self.histo_update = histo_update

        # Canciones
        canciones = [Cancion(datos, self.histo_update) for datos in canciones]

        self.arboles = ListaDoble()
        self.arboles.agregar_final(ArbolBinario(Cad.id))
        self.arboles.agregar_final(ArbolBinario(Cad.nombre))
        self.arboles.agregar_final(ArbolBinario(Cad.artista))
        self.arboles.agregar_final(ArbolBinario(Cad.album))
        self.arboles.agregar_final(ArbolBinario(Cad.genero))
        self.arboles.agregar_final(ArbolBinario(Cad.duracion))

        for cancion in canciones:
            for i in range(self.arboles.size()):
                self.arboles.get(i).insertar(cancion)

    # Consultar
    def buscar(self):
        print()
        print("--- Buscar ----")
        canciones = self.buscar_interna()
        if isinstance(canciones, ListaDoble):
            canciones.mostrar_adelante()

    def elegir_interna(self):

        canciones = self.buscar_interna()
        if isinstance(canciones, ListaDoble):

            print("0) Atrás")
            size = canciones.size()
            for i in range(size):
                print(f"{i + 1}) {canciones.get(i)}")

            opcion = self.verificar(0, size)
            if opcion == 0:
                return None
            return canciones.get(opcion - 1)

        else:
            return None

    def buscar_interna(self):
        print("0) Atrás")
        print("1) ID")
        print("2) Nombre")
        print("3) Artista")
        print("4) Album")
        print("5) Genero")
        print("6) Duración")

        orden, mensaje = Cad.id, "el dato"

        opcion = self.verificar(1, 6)
        match opcion:
            case 0: return None
            case 1: orden, mensaje = 0, "el ID"
            case 2: orden, mensaje = 1, "el nombre"
            case 3: orden, mensaje = 2, "el artista"
            case 4: orden, mensaje = 3, "el album"
            case 5: orden, mensaje = 4, "el genero"
            case 6: orden, mensaje = 5, "la duración"

        print(f"Introduce {mensaje} para la canción")
        dato = input("> ")

        canciones = self.arboles.get(orden).buscar(dato)
        return canciones

    # Mostrar
    def mostrar(self):
        print()
        print("--- Mostrar ---")
        self.arboles.get(0).preorden()

    def orden(self):
        pass
