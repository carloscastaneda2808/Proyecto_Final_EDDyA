import os
from Settings.SQL import SQL
from Settings.Cad import Cad

from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular

from Gestor.Cancion import Cancion
from Gestor.AdminPlaylist import AdminPlaylist
from Gestor.Biblioteca import Biblioteca
from Gestor.Reproductor import Reproductor

from Estructuras_Datos.Dicc import Dicc

class Menu:
    # La variable self.arboles representa los 6 árboles
    def __init__(self, get_input, verificar, biblioteca, clear):
        # Setup
        self.get_input = get_input
        self.verificar = verificar
        self.clear = clear
        self.biblioteca = biblioteca
        self.reproductor = Reproductor()
        self.admin = AdminPlaylist()

        # Funciones
        self.funciones = ListaDobleCircular()
        self.funciones.agregar_final(Dicc(Cad.inicio, self.inicio))
        self.funciones.agregar_final(Dicc(Cad.mostrar_biblioteca, self.mostrar_biblioteca))
        self.funciones.agregar_final(Dicc(Cad.buscar_cancion, self.buscar_cancion))
        self.funciones.agregar_final(Dicc(Cad.modificar_playlist, self.modificar_playlist))
        self.funciones.agregar_final(Dicc(Cad.elegir_playlist, self.elegir_playlist))
        self.funciones.agregar_final(Dicc(Cad.reproducir, self.reproducir))
        self.funciones.agregar_final(Dicc(Cad.cola, self.cola))
        self.funciones.agregar_final(Dicc(Cad.favoritos, self.favoritos))
        self.funciones.agregar_final(Dicc(Cad.historial, self.historial))
        self.funciones.agregar_final(Dicc(Cad.ordenar, self.ordenar))

    def inicio(self):

        print("=== 网抑云 ===")
        print("0) Cerrar")
        print("1) Mostrar biblioteca")
        print("2) Buscar canción")
        print("3) Modificar lista de reproducción")
        print("4) Elegir lista de reproducción")
        print("5) Reproducir")
        print("6) Cola")
        print("7) Favoritos")
        print("8) Historial")
        print("9) Ordenar canciones")

        opcion = self.verificar(0, 9)

        self.clear()
        match opcion:

            case 0: self.get_input(Cad.salir)
            case 1: self.get_input(Cad.biblioteca)
            case 2: self.get_input(Cad.buscar_cancion)
            case 3: self.get_input(Cad.modificar_playlist)
            case 4: self.get_input(Cad.elegir_playlist)
            case 5: self.get_input(Cad.reproducir)
            case 6: self.get_input(Cad.cola)
            case 7: self.get_input(Cad.favoritos)
            case 8: self.get_input(Cad.historial)
            case 9: self.get_input(Cad.ordenar)

        print()


    def mostrar_biblioteca(self):
        print("==== Biblioteca ====")
        print()
        self.get_input(Cad.inicio)


    def buscar_cancion(self):
        print("==== Buscar canción ====")
        print()
        self.get_input(Cad.inicio)


    def modificar_playlist(self):
        print("==== Modificar lista de reproducción ====")
        print()
        self.get_input(Cad.inicio)


    def elegir_playlist(self):
        print("==== Elegir lista de reproducción ====")
        print()
        self.get_input(Cad.inicio)


    def reproducir(self):
        print("==== Reproductor ====")
        print()
        self.get_input(Cad.inicio)


    def cola(self):
        print("==== Cola de reproducción ====")
        print()
        self.get_input(Cad.inicio)


    def favoritos(self):
        print("==== Favoritos ====")
        print()
        self.get_input(Cad.inicio)


    def historial(self):
        print("==== Historial ====")
        print()
        self.get_input(Cad.inicio)


    def ordenar(self):
        print("==== Ordenar canciones ====")
        print()
        self.get_input(Cad.inicio)


    def update(self, state):
        for i in range(self.funciones.size()):
            funcion = self.funciones.get(i)

            if state == funcion.key:
                funcion.value()
                return

class Main:
    def __init__(self):
        # Setup
        self.sql = SQL()
        self.state = Cad.inicio
        self.running = True
        self.permission_clear = False

        # Biblioteca
        canciones = self.sql.consultar()
        canciones = [Cancion(datos) for datos in canciones]
        self.biblioteca = Biblioteca(canciones)

        # Menu
        self.menu = Menu(self.get_input, self.verificar, self.biblioteca, self.clear)

        # Ventanas
        self.windows = ListaDobleCircular()
        self.windows.agregar_final(Cad.inicio)
        self.windows.agregar_final(Cad.mostrar_biblioteca)
        self.windows.agregar_final(Cad.buscar_cancion)
        self.windows.agregar_final(Cad.modificar_playlist)
        self.windows.agregar_final(Cad.elegir_playlist)
        self.windows.agregar_final(Cad.reproducir)
        self.windows.agregar_final(Cad.cola)
        self.windows.agregar_final(Cad.favoritos)
        self.windows.agregar_final(Cad.historial)
        self.windows.agregar_final(Cad.ordenar)

    def get_input(self, data):
        if data == Cad.salir:
            self.running = False

        if self.windows.buscar(data) is not None:
            self.state = data

    def verificar(_, menor, mayor, mensaje = "Elige opción: "):

        while True:

            try:
                opcion = int(input(f"{mensaje}"))

                if opcion < menor or opcion > mayor:
                    raise ValueError(f"Opción fuera de rango ({menor}-{mayor})")
                break

            except ValueError as e:
                print(e)

        return opcion

    def clear(self):
        if self.permission_clear:
            os.system('cls')

    def run(self):
        while self.running:
            self.menu.update(self.state)

if __name__ == "__main__":
    main = Main()
    main.run()