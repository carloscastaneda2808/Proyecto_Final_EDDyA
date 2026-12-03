from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular
from Estructuras_Datos.DobleCola import DobleCola

from Admin.Cancion import Cancion

class Reproductor:
    def __init__(self, get_input, verificar, clear, biblio_elegir, gesto_elegir):
        # Setup
        self.get_input = get_input
        self.verificar = verificar
        self.clear = clear
        self.biblio_elegir = biblio_elegir
        self.gesto_elegir = gesto_elegir

        # playlist
        self.play = None
        self.cola = DobleCola()
        self.cancion = None
        self.aleat = False
        self.repet = False

    # Modificar
    def aleatorio(self):
        print()
        print("--- Aleatorio ---")
        self.aleat = not self.aleat
        if self.aleat:
            print("Aleatorio activado")
        else:
            print("Aleatorio desactivado")

    def repetir(self):
        print()
        print("--- Repetir ---")
        self.repet = not self.repet
        if self.repet:
            print("Repetir activado")
        else:
            print("Repetir desactivado")

    def cambiar(self, playlists):
        print()
        print("--- Cambiar ---")
        print("0) Atrás")

        size = playlists.size()
        for i in range(size):
            print(f"{i + 1}) {playlists.get(i)}")

        opcion = self.verificar(0, size)
        if opcion == 0:
            return

        play = playlists.get(opcion - 1)
        self.cambiar_play(play)

    def cambiar_play(self, play):
        self.play = play
        self.cancion = self.play.canciones.first()

    def cambiar_cancion(self, cancion):
        if isinstance(cancion, Cancion):
            self.cancion.pause()
            self.cancion = cancion

    def agregar_final(self):
        print()
        print("--- Agregar Final ---")
        cancion = self.biblio_elegir()
        if not isinstance(cancion, Cancion):
            print("No se agrego")
            return
        self.cola.enqueue_rear(cancion)
        print(f"Se agrego: {cancion}")

    def agregar_inicio(self):
        print()
        print("--- Agregar Inicio ---")
        cancion = self.biblio_elegir()
        if not isinstance(cancion, Cancion):
            print("No se agrego")
            return
        self.cola.enqueue_front(cancion)
        print(f"Se agrego: {cancion}")

    # Consultar
    def actual(self):
        print()
        print("--- Actual ---")
        if not isinstance(self.cancion, Cancion):
            print("No hay canción actual")
            return
        print(f"Canción actual: {self.cancion}")

    # Reproductor
    def click(self):
        print()
        print("--- Click ---")
        if not isinstance(self.cancion, Cancion):
            print("No hay canción actual")
            return

        running = self.cancion.click()
        if running:
            print(f"Esta corriendo: {self.cancion}")
        else:
            print(f"Esta en pausa: {self.cancion}")

    def siguiente(self):
        print()
        print("--- Siguiente ---")

        cancion = self.cola.dequeue_front()
        if isinstance(cancion, Cancion):
            self.cambiar_cancion(cancion)
            print(f"Canción actual (por cola): {cancion}")
            return

        cancion = self.play.siguiente(self.repet)
        if not isinstance(cancion, Cancion):
            print("No hay canción siguiente")
            return

        self.cambiar_cancion(cancion)
        print(f"Canción actual: {self.cancion}")

    def anterior(self):
        print()
        print("--- Anterior ---")

        cancion = self.play.anterior(self.repet)
        if not isinstance(cancion, Cancion):
            print("No hay canción anterior")
            return

        self.cambiar_cancion(cancion)
        print(f"Canción actual: {self.cancion}")

    def seleccionar(self):
        print()
        print("--- Seleccionar ---")
        cancion = self.play.elegir_interna()
        if cancion is None:
            print("No se selecciono la canción")
            return

        self.play.cambiar_peon(cancion)
        self.cambiar_cancion(cancion)
        print(f"Canción actual: {self.cancion}")
