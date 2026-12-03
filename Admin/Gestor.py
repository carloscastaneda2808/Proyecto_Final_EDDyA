from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular
from Estructuras_Datos.Lista_Double_Enlazada import ListaDoble

from Admin.Cancion import Cancion

class Gestor:
    def __init__(self, get_input, verificar, clear, biblio_elegir):
        # Setup
        self.get_input = get_input
        self.verificar = verificar
        self.clear = clear
        self.biblio_elegir = biblio_elegir

        # playlists
        self.playlists = ListaDoble()

    # Modificar
    def agregar(self):
        print()
        print("--- Agregar ---")
        print("Introduce el nombre")
        nombre = input("> ")
        play = Playlist(nombre, self.get_input, self.verificar, self.clear, self.biblio_elegir)
        self.playlists.agregar_final(play)

    def eliminar(self):
        print()
        print("--- Eliminar ---")
        play = self.elegir_interna()
        self.playlists.eliminar(play)

    # Consultar
    def elegir(self):
        print()
        print("--- Buscar ---")
        return self.elegir_interna()

    def elegir_interna(self):
        print("0) Atrás")
        size = self.playlists.size()
        for i in range(size):
            print(f"{i + 1}) {self.playlists.get(i)}")

        opcion = self.verificar(0, size)
        if opcion == 0:
            return None
        return self.playlists.get(opcion - 1)

    def editar(self):
        print()
        print("--- Editar ---")
        play = self.elegir_interna()
        if isinstance(play, Playlist):
            play.editar()

    # Mostrar
    def mostrar(self):
        print()
        print("--- Mostrar ---")
        self.playlists.mostrar_adelante()


class Playlist:
    def __init__(self, nombre, get_input, verificar, clear, biblio_elegir):
        # Setup
        self.get_input = get_input
        self.verificar = verificar
        self.clear = clear
        self.biblio_elegir = biblio_elegir

        self.nombre = str(nombre)
        self.canciones = ListaDobleCircular()

    # Editar
    def editar(self):
        print()
        print(f"--- Lista: {self.nombre} ---")
        print("0) Atrás")
        print("1) Agregar")
        print("2) Eliminar")
        print("3) Mostrar")
        print("4) Orden")

        opcion = self.verificar(0, 4)
        self.clear()
        match opcion:
            case 0: return
            case 1: self.agregar()
            case 2: self.eliminar()
            case 3: self.mostrar()
            case 4: self.orden()

        self.editar()

    # Modificar
    def agregar(self):
        print()
        print("--- Agregar ---")
        cancion = self.biblio_elegir()
        if cancion is not None:
            self.canciones.agregar_final(cancion)

    def eliminar(self):
        print()
        print("--- Eliminar ---")
        cancion = self.elegir_interna()
        self.canciones.eliminar(cancion)

    def orden(self):
        pass

    # Consultar
    def elegir(self):
        pass

    def elegir_interna(self):
        print("0) Atrás")
        size = self.canciones.size()
        for i in range(size):
            print(f"{i + 1}) {self.canciones.get(i)}")

        opcion = self.verificar(0, size)
        if opcion == 0:
            return None
        return self.canciones.get(opcion - 1)

    # Mostrar
    def mostrar(self):
        print()
        print("--- Mostrar ---")
        self.canciones.mostrar_adelante()

    # Reproducir
    def reproducir(self):
        pass

    # Peon
    def siguiente(self, repet):
        return self.canciones.siguiente_peon(repet)

    def anterior(self, repet):
        return self.canciones.anterior_peon(repet)

    def cambiar_peon(self, cancion):
        return self.canciones.cambiar_peon(cancion)

    # str
    def __str__(self):
        return self.nombre