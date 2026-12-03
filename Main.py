from Canciones.Arbol_Binario import ArbolBinario
from Canciones.SQL import SQL
from Estructuras_Datos.Lista_Double_Circular import ListaDobleCircular
from Estructuras_Datos.Settings import Cad
from Estructuras_Datos.Deque import Deque
from Estructuras_Datos.Lista_Double_Enlazada import ListaDoble
from Estructuras_Datos.Pila import Pila
import os


class Menu:
    # La variable self.arboles representa los 6 árboles
    def __init__(self, get_input, verificar, arboles):
        self.get_input = get_input
        self.verificar = verificar
        self.arboles = arboles
        self.funciones = {
            # Ventana principal
            Cad.inicio: self.inicio,

            # Ventanas de inicio
            Cad.biblioteca: self.biblioteca,
            Cad.buscar: self.buscar,
            Cad.lista_de_reproduccion: self.lista_de_reproduccion,
            Cad.reproducir: self.reproducir,
            Cad.cola: self.cola,
            Cad.favoritos: self.favoritos,
            Cad.historial: self.historial,
            Cad.ordenar: self.ordenar,
            Cad.aleatorio: self.aleatorio,

            # Ventanas de lista_de_reproduccion
            Cad.mostrar_lista_de_reproduccion: self.mostrar_lista_de_reproduccion,
            Cad.crear_agregar: self.crear_agregar,
            Cad.crear_eliminar: self.crear_eliminar,
            Cad.crear_reproducir: self.crear_reproducir,
            Cad.cambiar_orden: self.cambiar_orden,
            Cad.repetir_lista: self.repetir_lista,

            # ventanas de cola
            Cad.agregar_a_la_cola: self.agregar_a_la_cola,
            Cad.agregar_siguiente_cola: self.agregar_siguiente_cola,
            Cad.reproducir_cola: self.reproducir_cola,

            # lista de favoritos
            Cad.agregar_favoritos: self.agregar_favoritos
        }
        # La lista donde se guardan las canciones que se quieren reproducir
        self.lista_reproduccion = ListaDobleCircular()
        self.listaCancionReproducir = Deque()
        self.reproduciendo = None
        self.indiceActual = 0

        # repetir lista
        self.estado_repetir_lista = False

        # cola de reproducción
        self.colaReproduccion = Deque()

        # lista de favoritos
        self.listaFavoritos = ListaDoble()

        # historial
        self.historial = Pila()

    def inicio(self):

        print("=== 网抑云 ===")
        print("0) Cerrar")
        print("1) Mostrar biblioteca")
        print("2) Buscar canción")
        print("3) Lista de reproducción")
        print("4) Cola de reproducción")
        print("5) Favoritos")
        print("6) Historial")
        print("7) Búsqueda de canciones")
        print("8) Reproducción aleatoria")

        opcion = self.verificar(0, 10)

        os.system('cls')
        match opcion:

            case 0: self.get_input(Cad.salir)
            case 1: self.get_input(Cad.biblioteca)
            case 2: self.get_input(Cad.buscar)
            case 3: self.get_input(Cad.lista_de_reproduccion)
            case 4: self.get_input(Cad.cola)
            case 5: self.get_input(Cad.favoritos)
            case 6: self.get_input(Cad.historial)
            case 7: self.get_input(Cad.buscar)
            case 8: self.get_input(Cad.aleatorio)

        print()

    def biblioteca(self):
        print("=== Biblioteca ===")
        print()
        self.arboles[Cad.id].preorden()
        self.get_input(Cad.inicio)

    def buscar(self):
        print("=== Buscar ===")
        print("0) Atrás")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:
            case 0:
                print()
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
        if len(canciones) == 1:
            print("La canción encontrada es:")
            print(f"\n{canciones[0]}\n")

        elif len(canciones) > 1:
            print("Las canciones encontradas son:")
            print()
            for cancion in canciones:
                print(f"{cancion}\n")
        else:
            print("No se encontró la canción")
            print()

        self.get_input(Cad.buscar)

    # ===============  lista de reproduccion  ======================

    def lista_de_reproduccion(self):

        print("=== Lista de reproducción ===")
        print("0) Atrás")
        print("1) Agregar una canción")
        print("2) Eliminar una canción")
        print("3) Mostrar todas las canciones")
        print("4) Seleccionar una canción para reproducir")
        print("5) Cambiar el orden de las canciones")
        print("6) Repetir la lista")
        print("7) Reproducir")

        opcion = self.verificar(0, 7)

        os.system('cls')
        match opcion:


            case 0:
                self.get_input(Cad.inicio)
                print()
                return
            case 1: self.get_input(Cad.crear_agregar)
            case 2: self.get_input(Cad.crear_eliminar)
            case 3: self.get_input(Cad.mostrar_lista_de_reproduccion)
            case 4: self.get_input(Cad.crear_reproducir)
            case 5: self.get_input(Cad.cambiar_orden)
            case 6: self.get_input(Cad.repetir_lista)
            case 7: self.get_input(Cad.reproducir)

        print()
        pass

    def crear_agregar(self):
        print("=== Agregar una Canción ===")
        print("0) Atrás")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:

            case 0:
                print()
                self.get_input(Cad.lista_de_reproduccion)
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
        cancion = None

        if len(canciones) == 1:
            print("La canción encontrada es:")
            print(f"\n{canciones[0]}\n")
            cancion = canciones[0]

        elif len(canciones) > 1:
            print("=== Elegir canción ===")
            for i in range(len(canciones)):
                print(f"{i+1}) {canciones[i].str_nombre()}\n")

            print("Varias canciones comparten ese dato")
            print("Elige una canción")
            cancion = canciones[self.verificar(1, len(canciones), "> ")]
            # self.verificar(1, 3) -> 1
            # canciones[1] -> cancion
            # cancion

        else:
            print("No se encontró la canción")

        if cancion is not None:

            self.lista_reproduccion.agregar_final(cancion.datos.values())
            print("La canción se añadió a la lista de reproducción")

        print()
        self.get_input(Cad.lista_de_reproduccion)

    def crear_eliminar(self):
        print("=== Eliminar una Canción ===")
        print("0) Atrás")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:

            case 0:
                print()
                self.get_input(Cad.lista_de_reproduccion)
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
        cancion = None


        if len(canciones) == 1:
            print("La canción encontrada es:")
            print(f"\n{canciones[0]}\n")
            cancion = canciones[0]

        elif len(canciones) > 1:
            print("=== Elegir canción ===")
            for i in range(len(canciones)):
                print(f"{i+1}) {canciones[i].str_nombre()}\n")

            print("Varias canciones comparten ese dato")
            print("Elige una canción")
            cancion = canciones[self.verificar(1, len(canciones), "> ")]

        else:
            print("No se encontró la canción")

        if cancion is not None:

            if self.lista_reproduccion.eliminar(cancion.datos.values()):
                print(F"La canción ¨{cancion.datos[Cad.nombre]}¨ se eliminó de la lista de reproducción")
            else:
                print("La canción ¨{cancion.datos[Cad.nombre]}¨ no pertenecía a la lista de reproducción")

        print()
        self.get_input(Cad.lista_de_reproduccion)

    def mostrar_lista_de_reproduccion(self):
        if self.lista_reproduccion.head != None:
            print("=== Canciones de la lista de reproducción ===")
            print()
            self.lista_reproduccion.mostrar_cancion()

        else:
            print("No hay canción guardada en la lista de reproducción")

        print()
        self.get_input(Cad.lista_de_reproduccion)
        return

    def crear_reproducir(self):
        print("=== Reproducir cancion ===")
        self.lista_reproduccion.mostrar_adelante()
        print()

        print("=== Buscar ==")
        print("0) Atrás")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:

            case 0:
                print()
                self.get_input(Cad.lista_de_reproduccion)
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
        cancion = None

        if len(canciones) == 1:
            print("La canción encontrada es:")
            print(f"\n{canciones[0]}\n")
            cancion = canciones[0]

        elif len(canciones) > 1:
            print("=== Elegir canción ===")
            for i in range(len(canciones)):
                print(f"{i+1}) {canciones[i].str_nombre()}\n")

            print("Varias canciones comparten ese dato")
            print("Elige una canción")
            cancion = canciones[self.verificar(1, len(canciones), "> ") - 1]

        else:
            print("No se encontró la canción")

        if cancion:
            cancion = self.lista_reproduccion.buscarCancion(cancion.datos.values())

            if cancion:
                print(cancion.str_reproduccion)
                self.listaCancionReproducir.enqueue(cancion)
            else:
                print("Esa canción no esta en la lista de reproducción")

        print()
        self.get_input(Cad.lista_de_reproduccion)

    def cambiar_orden(self):
        print("=== Cambiar el orden de las canciones ===")

        self.lista_reproduccion.mostrar_adelante()
        print()

        print("0) Atrás")
        print("1) Orden por ID")
        print("2) Orden por nombre")
        print("3) Orden por artista")
        print("4) Orden por álbum")
        print("5) Orden por género")
        print("6) orden por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:

            case 0:
                print()
                self.get_input(Cad.lista_de_reproduccion)
                return
            case 1: orden, mensaje = Cad.id, "el ID"
            case 2: orden, mensaje = Cad.nombre, "el nombre"
            case 3: orden, mensaje = Cad.artista, "el artista"
            case 4: orden, mensaje = Cad.album, "el álbum"
            case 5: orden, mensaje = Cad.genero, "el género"
            case 6: orden, mensaje = Cad.duracion, "la duración"

        canciones = []
        actual = self.lista_reproduccion.head

        if actual:
            while True:
                canciones.append(actual)
                actual = actual.siguiente

                if actual == self.lista_reproduccion.head:
                    break

        longitud_canciones = len(canciones)

        print("=== Ordenar canciones ==")
        print("0) Atrás")
        print("1) Minimo a maximo")
        print("2) Maximo a minimo")

        if longitud_canciones == 1:
            print("La canción ya esta ordenada")
            print(canciones)

        else:

            match self.verificar(0, 2):
                case 0:
                    print()
                    self.get_input(Cad.lista_de_reproduccion)
                    return
                case 1:

                    for i in range(longitud_canciones):

                        for j in range(longitud_canciones - i - 1):

                            if canciones[j].datos[orden] > canciones[j + 1].datos[orden]:
                                aux = canciones[j]
                                canciones[j] = canciones[j + 1]
                                canciones[j + 1] = aux

                case 2:

                    for i in range(longitud_canciones):

                        for j in range(longitud_canciones - i - 1):

                            if canciones[j].datos[orden] < canciones[j + 1].datos[orden]:
                                aux = canciones[j]
                                canciones[j] = canciones[j + 1]
                                canciones[j + 1] = aux

            os.system('cls')

            print("La canción ya esta ordenada")
            for cancion in canciones:
                print(cancion.datos)

        # Crear una nueva lista para guardar las canciones ordenadas
        # Porque la lista anterior todavía contiene las canciones originales
        lista_ordenada = ListaDobleCircular()

        for cancion in canciones:

            datos = (
                cancion.datos[Cad.id],
                cancion.datos[Cad.nombre],
                cancion.datos[Cad.artista],
                cancion.datos[Cad.album],
                cancion.datos[Cad.genero],
                cancion.datos[Cad.duracion]
            )

            lista_ordenada.agregar_final(datos)

        self.lista_reproduccion = lista_ordenada
        self.indiceActual = 0

        if self.reproduciendo != None:
            self.reproduciendo = canciones[self.indiceActual]

        print()
        self.get_input(Cad.lista_de_reproduccion)

    def repetir_lista(self):

        print("===  Repetir la lista ===")
        print()

        print("0) Atrás")
        print("1) Activar repetición")
        print("2) Desactivar repetición")

        opcion = self.verificar(0, 2)

        os.system('cls')
        match opcion:

            case 0:
                self.get_input(Cad.salir)

            case 1:
                self.estado_repetir_lista = True
                print("Repetición de canciones activada")

            case 2:
                self.estado_repetir_lista = False
                print("Repetición de canciones desactivada")

        print()
        self.get_input(Cad.lista_de_reproduccion)

    def reproducir(self, orden = None):
        print("=== Reproducir ===")
        print()

        print("0) Atrás")
        print("1) Reproducir la canción actual")
        print("2) Pasar a la siguiente canción")
        print("3) Regresar a la canción anterior")
        print("4) Consultar cuál es la canción que se encuentra actualmente en reproducción")

        if orden == None:
            cancion = None
        else:
            cancion = orden

        print()
        if self.estado_repetir_lista == False:
            print("Repetición de canciones desactivada")
        else:
            print("Repetición de canciones activada")

        print()

        opcion = self.verificar(0, 4)

        os.system('cls')
        match opcion:

            case 0:

                print()
                self.get_input(Cad.lista_de_reproduccion)
                return

            case 1:

                if self.lista_reproduccion.head == None:
                    print()
                    print("No hay canciones en la lista de reproducción")
                    print()
                    self.get_input(Cad.reproducir)
                    return

                if self.listaCancionReproducir.is_empty() == True:
                    actual = self.lista_reproduccion.head

                    while True:
                        self.listaCancionReproducir.enqueue(actual)
                        actual = actual.siguiente

                        if actual == self.lista_reproduccion.head:
                            break

                    self.indiceActual = 0
                    self.reproduciendo = self.listaCancionReproducir.enqueue_por_id(self.indiceActual)
                    cancion = self.reproduciendo
                    self.historial_update(cancion)

            case 2:

                if self.listaCancionReproducir.is_empty() == True:
                    print()
                    print("No hay canción o lista de canciónes que esta reproduciendo")
                    self.get_input(Cad.reproducir)
                    return

                if self.indiceActual == self.listaCancionReproducir.size() - 1:

                    if self.estado_repetir_lista == True:
                        self.indiceActual = 0

                    else:
                        print()
                        print("No hay una canción siguiente")
                        self.get_input(Cad.reproducir)
                        return

                else:
                    self.indiceActual += 1

                cancion = self.listaCancionReproducir.enqueue_por_id(self.indiceActual)
                self.reproduciendo = cancion
                self.historial_update(cancion)


            case 3:

                if self.listaCancionReproducir.is_empty() == True:
                    print()
                    print("No hay canción o lista de canciónes que esta reproduciendo")
                    self.get_input(Cad.reproducir)
                    return

                if self.indiceActual == 0:

                    if self.estado_repetir_lista == True:
                        self.indiceActual = self.listaCancionReproducir.size() - 1

                    else:
                        print()
                        print("No hay una canción anterior")
                        self.get_input(Cad.reproducir)
                        return

                else:
                    self.indiceActual -= 1

                cancion = self.listaCancionReproducir.enqueue_por_id(self.indiceActual)
                self.reproduciendo = cancion
                self.historial_update(cancion)

            case 4:

                if self.reproduciendo == None:
                    print()
                    print("No hay canción o lista de canciónes que esta reproduciendo")
                    self.get_input(Cad.reproducir)
                    return

                print(self.reproduciendo)
                print()

        self.get_input(Cad.reproducir)
        return

    # ==================  Cola de reproducción  =========================

    def cola(self):
        print("=== Cola ===")
        print()

        print("0) Atrás")
        print("1) Agregar a la cola")
        print("2) Agregar a “siguiente”")
        print("3) Reproducir")
        print()
        opcion = self.verificar(0, 2)

        os.system('cls')
        match opcion:
            case 0:
                self.get_input(Cad.inicio)
                print()
                return

            case 1:
                self.get_input(Cad.agregar_a_la_cola)
                return

            case 2:
                self.get_input(Cad.agregar_siguiente_cola)
                return

            case 3:
                self.get_input(Cad.reproducir_cola)
                return

        print()
        pass

    def agregar_a_la_cola(self):
        print("=== Agregar una Canción ===")
        print("0) Atrás")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:

            case 0:
                print()
                self.get_input(Cad.lista_de_reproduccion)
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
        cancion = None

        if len(canciones) == 1:
            print("La canción encontrada es:")
            print(f"\n{canciones[0]}\n")
            cancion = canciones[0]

        elif len(canciones) > 1:
            print("=== Elegir canción ===")
            for i in range(len(canciones)):
                print(f"{i+1}) {canciones[i].str_nombre()}\n")

            print("Varias canciones comparten ese dato")
            print("Elige una canción")
            cancion = canciones[self.verificar(1, len(canciones), "> ")]

        else:
            print("No se encontró la canción")

        if cancion is not None:

            self.colaReproduccion.enqueue(cancion.datos.values())
            print("La canción se añadió a la Cola de reproducción")

        print()
        self.get_input(Cad.cola)

    def agregar_siguiente_cola(self):
        print("=== Agregar una Canción ===")
        print("0) Atrás")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:

            case 0:
                print()
                self.get_input(Cad.lista_de_reproduccion)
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
        cancion = None

        if len(canciones) == 1:
            print("La canción encontrada es:")
            print(f"\n{canciones[0]}\n")
            cancion = canciones[0]

        elif len(canciones) > 1:
            print("=== Elegir canción ===")
            for i in range(len(canciones)):
                print(f"{i+1}) {canciones[i].str_nombre()}\n")

            print("Varias canciones comparten ese dato")
            print("Elige una canción")
            cancion = canciones[self.verificar(1, len(canciones), "> ")]

        else:
            print("No se encontró la canción")

        if cancion is not None:

            self.colaReproduccion.enqueue_front(cancion.datos.values())
            print("La canción se añadió a la Cola de reproducción como siguiente canción")

        print()
        self.get_input(Cad.cola)

    def reproducir_cola(self, orden = None):
            print("=== Reproducir ===")
            print()

            print("0) Atrás")
            print("1) Reproducir la canción actual")
            print("2) Pasar a la siguiente canción")
            print("3) Regresar a la canción anterior")
            print("4) Consultar cuál es la canción que se encuentra actualmente en reproducción.")

            if orden == None:
                cancion = None
            else:
                cancion = orden

            print()
            if self.estado_repetir_lista == False:
                print("Repetición de canciones desactivada")
            else:
                print("Repetición de canciones activada")

            print()

            opcion = self.verificar(0, 4)

            os.system('cls')
            match opcion:

                case 0:

                    print()
                    self.get_input(Cad.lista_de_reproduccion)
                    return

                case 1:

                    if self.lista_reproduccion.head == None:
                        print()
                        print("No hay canciones en la lista de reproducción")
                        print()
                        self.get_input(Cad.reproducir)
                        return

                    if not self.listaCancionReproducir:
                        actual = self.lista_reproduccion.head

                        while True:
                            self.listaCancionReproducir.enqueue(actual)
                            actual = actual.siguiente

                            if actual == self.lista_reproduccion.head:
                                break

                        self.indiceActual = 0
                        self.reproduciendo = self.listaCancionReproducir.front()
                        cancion = self.reproduciendo
                        self.historial_update(cancion)

                case 2:

                    if self.listaCancionReproducir == []:
                        print()
                        print("No hay canción o lista de canciónes que esta reproduciendo")
                        self.get_input(Cad.reproducir)
                        return

                    if self.indiceActual == self.listaCancionReproducir.size() - 1:

                        if self.estado_repetir_lista == True:
                            self.indiceActual = 0

                        else:
                            print()
                            print("No hay una canción siguiente")
                            self.get_input(Cad.reproducir)
                            return

                    else:
                        self.indiceActual += 1

                    cancion = self.listaCancionReproducir.enqueue_por_id(self.indiceActual)
                    self.reproduciendo = cancion
                    self.historial_update(cancion)


                case 3:

                    if self.listaCancionReproducir.is_empty() == True:
                        print()
                        print("No hay canción o lista de canciónes que esta reproduciendo")
                        self.get_input(Cad.reproducir)
                        return

                    if self.indiceActual == 0:

                        if self.estado_repetir_lista == True:
                            self.indiceActual = self.listaCancionReproducir.size() - 1

                        else:
                            print()
                            print("No hay una canción anterior")
                            self.get_input(Cad.reproducir)
                            return

                    else:
                        self.indiceActual -= 1

                    cancion = self.listaCancionReproducir.enqueue_por_id(self.indiceActual)
                    self.reproduciendo = cancion
                    self.historial_update(cancion)

                case 4:

                    if self.reproduciendo == None:
                        print()
                        print("No hay canción o lista de canciónes que esta reproduciendo")
                        self.get_input(Cad.reproducir)
                        return

                    print(self.reproduciendo)
                    print()

            return self.reproducir(cancion)

    # ===================== Lista de favoritos ===========================

    def favoritos(self):
        print("=== Lista de favoritos ===")
        print()

        print("0) Atrás")
        print("1) Agregar")
        print("2) Eleminar")
        print("3) Mostrar")
        print()
        opcion = self.verificar(0, 2)

        os.system('cls')
        match opcion:
            case 0:
                self.get_input(Cad.inicio)
                print()
                return

            case 1:
                self.get_input(Cad.inicio)
                return

            case 2:

                return

            case 3:

                return

        print()
        pass

    def agregar_favoritos(self):

        print("=== Agregar una Canción ===")
        print("0) Atrás")
        print("1) Buscar por ID")
        print("2) Buscar por nombre")
        print("3) Buscar por artista")
        print("4) Buscar por álbum")
        print("5) Buscar por género")
        print("6) Buscar por duración")
        print()
        orden, mensaje = "", "el dato"

        opcion = self.verificar(0, 6)

        os.system('cls')
        match opcion:

            case 0:
                print()
                self.get_input(Cad.favoritos)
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
        cancion = None

        if len(canciones) == 1:
            print("La canción encontrada es:")
            print(f"\n{canciones[0]}\n")
            cancion = canciones[0]

        elif len(canciones) > 1:
            print("=== Elegir canción ===")
            for i in range(len(canciones)):
                print(f"{i+1}) {canciones[i].str_nombre()}\n")

            print("Varias canciones comparten ese dato")
            print("Elige una canción")
            cancion = canciones[self.verificar(1, len(canciones), "> ")]

        else:
            print("No se encontró la canción")

        if cancion is not None:
            self.listaFavoritos.insertar_final(cancion.datos.values())


        print()
        self.get_input(Cad.cola)


    # ========================== Historial ===============================

    def historial(self):
        print("=== Historial ===")
        self.historial.print()
        print()
        self.get_input(Cad.inicio)
        pass

    def historial_update(self, cancion):
        self.historial.push(cancion.datos.values())
        print("Se actualizo el historial.")
        print()

    # ====================================================================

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
        funcion = self.funciones.get(state)
        if funcion:
            funcion()


"""
que tipo de dato

busca en el arbol -> cancion -> datos

Nodo(*datos)

si la cancion esta dentro de la lista
se reproduce

"""


# menu
#---Lista de reproduccion
#------Agregar
#------Eleminar
#------Mostrar
#------Seleccionar

"""
inicio
-- Mostrar biblioteca
-- Buscar canción
-- crear Lista de reproducción
    -- 2.2.1 agregar cancion
    -- 2.2.2 eliminar cancion
    -- 2.2.3 Mostrar lista
-- 2.3 Cola de reproduccion

-- Reproducir
-- Agregar a cola
-- Agregar a siguiente (inmediato)
-- Favoritos
-- Historial
-- Ordenar canciones
-- Repro
"""
class Main:
    def __init__(self):
        self.state = Cad.inicio
        self.running = True
        self.windows = [Cad.inicio, Cad.biblioteca, Cad.buscar, Cad.lista_de_reproduccion
                        , Cad.reproducir, Cad.cola, Cad.favoritos, Cad.historial, Cad.ordenar, Cad.aleatorio,
                        Cad.crear_agregar, Cad.crear_reproducir, Cad.crear_eliminar,
                        Cad.cambiar_orden, Cad.repetir_lista, Cad.agregar_a_la_cola, Cad.reproducir_cola
                        ,Cad.agregar_siguiente_cola, Cad.agregar_favoritos, Cad.mostrar_lista_de_reproduccion]

        self.sql = SQL()
        self.menu = Menu(self.get_input, self.verificar, self.import_sql())

    def get_input(self, data):
        if data == Cad.salir:
            self.running = False

        if data in self.windows:
            self.state = data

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