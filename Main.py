from Estructuras_Datos.Settings import Cad
from Canciones.Arbol_Binario import ArbolBinario
from Canciones.SQL import SQL

class Menu:
    # La variable self.arboles representa los 6 árboles
    def __init__(self, get_input, verificar, arboles):
        self.get_input = get_input
        self.verificar = verificar
        self.arboles = arboles

    def inicio(self):
        print("=== 网抑云 ===")
        print("0) Salir")
        print("1) Mostrar biblioteca")
        print("2) Buscar canción")
        print("3) Crear lista de reproducción")
        print("4) Mostrar lista de reproducción")
        print("5) Reproducir")
        print("6) Agregar a cola")
        print("7) Agregar a siguiente (inmediato)")
        print("8) Favoritos")
        print("9) Historial")
        print("10) Ordenar canciones")
        print("11) Reproducción aleatoria")

        match self.verificar(0, 11):
            case 0: self.get_input(Cad.salir)
            case 1: self.get_input(Cad.biblioteca)
            case 2: self.get_input(Cad.buscar)
            case 3: self.get_input(Cad.crear)
            case 4: self.get_input(Cad.mostrar)
            case 5: self.get_input(Cad.reproducir)
            case 6: self.get_input(Cad.cola)
            case 7: self.get_input(Cad.siguiente)
            case 8: self.get_input(Cad.favoritos)
            case 9: self.get_input(Cad.historial)
            case 10: self.get_input(Cad.ordenar)
            case 11: self.get_input(Cad.aleatorio)

        print()

    def biblioteca(self):
        print("=== Biblioteca ===")
        print()
        self.arboles[Cad.id].preorden()
        self.get_input(Cad.inicio)
        pass

    def buscar(self):
        print("=== Buscar ===")
        print("0) Inicio")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        match self.verificar(0, 6):
            case 0:
                self.get_input(Cad.inicio)
                return
            case 1: orden, mensaje = Cad.id, "el ID"
            case 2: orden, mensaje = Cad.nombre, "el nombre"
            case 3: orden, mensaje = Cad.artista, "el artista"
            case 4: orden, mensaje = Cad.album, "el álbum"
            case 5: orden, mensaje = Cad.genero, "el género"
            case 6: orden, mensaje = Cad.duracion, "la duración"

        print("=== Dato ===")
        print(f"Proporciona {mensaje} para buscar la canción")
        dato = input("> ")
        print()

        canciones = self.arboles[orden].buscar(dato)
        for cancion in canciones:
            print(f"{cancion}\n")
        self.get_input(Cad.inicio)
        pass

    def crear(self):
        print("=== Crear ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def mostrar(self):
        print("=== Mostrar ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def reproducir(self):
        print("=== Reproducir ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def cola(self):
        print("=== Cola ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def siguiente(self):
        print("=== Siguiente ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def favoritos(self):
        print("=== Favoritos ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def historial(self):
        print("=== Historial ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def ordenar(self):
        print("=== Ordenar ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def aleatorio(self):
        print("=== Aleatorio ===")
        print()
        self.get_input(Cad.inicio)
        pass

    def update(self, state):
        match state:
            case Cad.inicio: self.inicio()
            case Cad.biblioteca: self.biblioteca()
            case Cad.buscar: self.buscar()
            case Cad.crear: self.crear()
            case Cad.mostrar: self.mostrar()
            case Cad.reproducir: self.reproducir()
            case Cad.cola: self.cola()
            case Cad.siguiente: self.siguiente()
            case Cad.favoritos: self.favoritos()
            case Cad.historial: self.historial()
            case Cad.ordenar: self.ordenar()
            case Cad.aleatorio: self.aleatorio()

class Main:
    def __init__(self):
        self.state = Cad.inicio
        self.running = True
        self.windows = [Cad.inicio, Cad.biblioteca, Cad.buscar, Cad.crear,
                        Cad.mostrar, Cad.reproducir, Cad.cola, Cad.siguiente,
                        Cad.favoritos, Cad.historial, Cad.ordenar, Cad.aleatorio]
        self.sql = SQL()
        self.menu = Menu(self.get_input, self.verificar, self.import_sql())

    def get_input(self, data):
        if data == Cad.salir:
            self.running = False

        for w in self.windows:
            if data == w:
                self.state = data
                break

    # Función que carga las canciones de la base de datos en 6 árboles, cada arbol tiene
    # distinto tipo en self.orden, los cuales son: id, nombre, artista, album, género y duración
    def import_sql(self):
        arboles = {
            Cad.id: ArbolBinario(Cad.id),
            Cad.nombre: ArbolBinario(Cad.nombre),
            Cad.artista: ArbolBinario(Cad.artista),
            Cad.album: ArbolBinario(Cad.album),
            Cad.genero: ArbolBinario(Cad.genero),
            Cad.duracion: ArbolBinario(Cad.duracion)
        }
        canciones = self.sql.consultar()
        for arbol in arboles.values():
            for cancion in canciones:
                arbol.insertar(cancion)
        return arboles

    def verificar(_, menor, mayor, mensaje = None):
        while True:
            try:
                if mensaje is None:
                    opcion = int(input(f"Elige opción: "))
                else:
                    opcion = int(input(f"{mensaje}"))

                if opcion < menor or opcion > mayor:
                    raise ValueError(f"Opción fuera de rango ({menor}-{mayor})")
                break

            except ValueError as e:
                print(e)

        return opcion

    def run(self):
        while self.running:
            self.menu.update(self.state)

if __name__ == "__main__":
    main = Main()
    main.run()