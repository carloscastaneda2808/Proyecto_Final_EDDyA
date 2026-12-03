from Estructuras_Datos.Pila import Pila

from Admin.Cancion import Cancion

class Historial:
    def __init__(self, get_input, verificar, clear):
        # Setup
        self.get_input = get_input
        self.verificar = verificar
        self.clear = clear

        # Canciones
        self.pila = Pila()

    # Modificar
    def update(self, cancion):
        if cancion != self.pila.peek():
            self.pila.push(cancion)

    # Consultar
    def elegir(self):
        pass

    # Mostrar
    def mostrar(self):
        print()
        print("--- Mostrar ---")
        self.pila.mostrar_adelante()