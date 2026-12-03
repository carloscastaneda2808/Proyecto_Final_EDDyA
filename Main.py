import os

from Settings.SQL import SQL
from Settings.Cad import Cad

from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular
from Estructuras_Datos.Lista_Double_Enlazada import ListaDoble
from Estructuras_Datos.Dicc import Dicc

from Admin.Cancion import Cancion
from Admin.Biblioteca import Biblioteca
from Admin.Gestor import Gestor
from Admin.Reproductor import Reproductor
from Admin.Favoritos import Favoritos
from Admin.Historial import Historial

class Menu:
    # La variable self.arboles representa los 6 árboles
    def __init__(self, get_input, verificar, clear, canciones):
        # Setup
        self.get_input = get_input
        self.verificar = verificar
        self.clear = clear

        # Admin
        self.histo = Historial(get_input, verificar, clear)
        self.bibli = Biblioteca(get_input, verificar, clear, canciones, self.histo.update)
        self.gesto = Gestor(get_input, verificar, clear, self.bibli.elegir_interna)
        self.repro = Reproductor(get_input, verificar, clear, self.bibli.elegir_interna, self.gesto.elegir_interna)
        self.favor = Favoritos(get_input, verificar, clear)

        # Funciones
        self.funciones = ListaDoble()
        self.funciones.agregar_final(Dicc(Cad.inicio, self.inicio))
        self.funciones.agregar_final(Dicc(Cad.biblioteca, self.biblioteca))
        self.funciones.agregar_final(Dicc(Cad.gestor, self.gestor))
        self.funciones.agregar_final(Dicc(Cad.reproductor, self.reproductor))
        self.funciones.agregar_final(Dicc(Cad.favoritos, self.favoritos))
        self.funciones.agregar_final(Dicc(Cad.historial, self.historial))

    def inicio(self):
        print()
        print("=== 网抑云 ===")
        print("0) Cerrar")
        print("1) Biblioteca")
        print("2) Gestor")
        print("3) Reproductor")
        print("4) Favoritos")
        print("5) Historial")

        opcion = self.verificar(0, 5)
        self.clear()
        match opcion:
            case 0: self.get_input(Cad.salir)
            case 1: self.get_input(Cad.biblioteca)
            case 2: self.get_input(Cad.gestor)
            case 3: self.get_input(Cad.reproductor)
            case 4: self.get_input(Cad.favoritos)
            case 5: self.get_input(Cad.historial)

    def biblioteca(self):
        print()
        print("=== Biblioteca ===")
        print("0) Atrás")
        print("1) Buscar canción")
        print("2) Mostrar")
        print("3) Orden")

        opcion = self.verificar(0, 5)
        self.clear()
        match opcion:
            case 0:
                self.get_input(Cad.inicio)
                return
            case 1: self.bibli.buscar()
            case 2: self.bibli.mostrar()
            case 3: self.bibli.orden()

        self.get_input(Cad.biblioteca)

    def gestor(self):
        print()
        print("=== Gestor ===")
        print("0) Atrás")
        print("1) Agregar")
        print("2) Eliminar")
        print("3) Editar")
        print("4) Mostrar")

        opcion = self.verificar(0, 5)
        self.clear()
        match opcion:
            case 0:
                self.get_input(Cad.inicio)
                return
            case 1: self.gesto.agregar()
            case 2: self.gesto.eliminar()
            case 3: self.gesto.editar()
            case 4: self.gesto.mostrar()

        self.get_input(Cad.gestor)

    def reproductor(self):
        print()
        print("=== Reproductor ===")
        print("0) Atrás")

        print("1) Click")
        print("2) Siguiente")
        print("3) Anterior")
        print("4) Seleccionar")

        print("5) Aleatorio")
        print("6) Repetir")
        print("7) Cambiar lista de reproducción")
        print("8) Agregar al final")
        print("9) Agregar al inicio")

        print("10) Actual")

        opcion = self.verificar(0, 10)
        self.clear()
        match opcion:
            case 0:
                self.get_input(Cad.inicio)
                return
            case 1: self.repro.click()
            case 2: self.repro.siguiente()
            case 3: self.repro.anterior()
            case 4: self.repro.seleccionar()
            case 5: self.repro.aleatorio()
            case 6: self.repro.repetir()
            case 7: self.repro.cambiar(self.gesto.playlists)
            case 8: self.repro.agregar_final()
            case 9: self.repro.agregar_inicio()
            case 10: self.repro.actual()

        self.get_input(Cad.reproductor)

    def favoritos(self):
        print()
        print("=== Favoritos ===")
        print("0) Atrás")
        print("1) Agregar")
        print("2) Eliminar")
        print("3) Buscar")
        print("4) Mostrar")

        opcion = self.verificar(0, 4)
        self.clear()
        match opcion:
            case 0:
                self.get_input(Cad.inicio)
                return
            case 1: self.favor.agregar()
            case 2: self.favor.eliminar()
            case 3: self.favor.elegir()
            case 4: self.favor.mostrar()
            case 5: self.favor.reproducir()

        self.get_input(Cad.favoritos)

    def historial(self):
        print()
        print("=== Historial ===")
        print("0) Atrás")
        print("1) Buscar")
        print("2) Mostrar")

        opcion = self.verificar(0, 2)
        self.clear()
        match opcion:
            case 0:
                self.get_input(Cad.inicio)
                return
            case 1: self.histo.elegir()
            case 2: self.histo.mostrar()

        self.get_input(Cad.historial)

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
        self.clear_permission = False

        # Menu
        self.menu = Menu(self.get_input, self.verificar, self.clear, self.sql.consultar())

        # Ventanas
        self.windows = ListaDoble()
        self.windows.agregar_final(Cad.inicio)
        self.windows.agregar_final(Cad.biblioteca)
        self.windows.agregar_final(Cad.gestor)
        self.windows.agregar_final(Cad.reproductor)
        self.windows.agregar_final(Cad.favoritos)
        self.windows.agregar_final(Cad.historial)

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
        if self.clear_permission:
            os.system('cls')

    def run(self):
        while self.running:
            self.menu.update(self.state)

if __name__ == "__main__":
    main = Main()
    main.run()