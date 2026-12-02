2.1. Datos de las canciones
2.2. Lista de reproducción
lista circular doble

2.2.1. Repetir la lista

2.2.2. Reproducir lista

2.3.1. Agregar a la cola
cola

2.3.2. Agregar a “siguiente”
doble cola, dequeue

2.4 Lista de favoritos
conjunto dinamico

2.5 Historial de reprodruccion
pila

2.6 Búsqueda de canciones
arbol binario, se puede buscar con nombre, album, cantante, duración, etc. En caso de que se repita imprimir todo.

2.7 Ordenamiento de canciones
arbol binario

Comandos:
    iniciar venv.:
        .venv\Scripts\Activate.ps1

Estructura del código:

Funciones:
    tuple -> Canción -> Función -> Canción

Cancion -> Clase (Se convertira en el nodo deseado para poder ser manipulada por la estructura de datos indicada)
Biblioteca -> Base de Datos
Buscar -> Arbol Binario
Orden -> Nose
Lista de Reproduccion -> Lista Enlazada Doble
Cola -> Cola
Favoritos -> ConjuntoDinaminco, cuando se reproduce se convierte en una Lista Enlazada Doble
Historial -> Pila

- Menu
    - Inicio
        - Biblioteca
        - Buscar
        - Modificar Lista de Reproducción
            - Nueva
                - Nombre
            - Existente
                - Buscar
                    - Agregar
                    - Eliminar
                    - Mostrar
                    - Orden
                    - Repetir
        - Elegir Lista de Reproducción
            - Buscar
        - Reproducir
            - Elegir (Si ya hay lista de reproduccion elegida no se pregunta)
                - Buscar
            
            - Actual
            - Siguiente
            - Anterior
            - Seleccionar
            - Consultar
            - Aleatorio
        - Cola
            - Agregar atrás
            - Agregar adelante
        - Favoritos
            - Agregar
            - Eliminar
            - Mostrar
        - Historial
            - Mostrar
        - Orden