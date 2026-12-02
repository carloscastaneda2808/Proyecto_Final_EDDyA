import psycopg2

class SQL:

    def __init__(self):
        self.conexion = psycopg2.connect(
            host = "localhost",
            database = "canciones",
            user = "usuario",
            password = "contrasenia",
            port = "5432"
        )

    def consultar(self):

        cursor = self.conexion.cursor()

        cursor.execute("SELECT * FROM canciones")

        resultados = cursor.fetchall()

        cursor.close()

        return resultados

    def insertar(self, cancion):

        cursor = self.conexion.cursor()


        sql = "INSERT INTO canciones (id, nombre, artista, album, genero, duracion) VALUES (%s, %s, %s, %s, %s, %s)"

        cursor.execute(sql, (id, cancion.nombre, cancion.artista, cancion.album, cancion.genero, cancion.duracion))

        self.conexion.commit()

        cursor.close()
