#pip install mysql-connector-python
import mysql.connector

class Conexion:
    @staticmethod
    def ConexionBaseDeDatos():
        try:
            conexion = mysql.connector.connect(user="root", password="",
                                               host="127.0.0.1",
                                               database="clientesdb",
                                               port="3306")
            print("Conexion correcta")
            return conexion
        except mysql.connector.Error as err:
            print("Error al conectarte a la base de datos: {}".format(err))
            return None

if __name__ == "__main__":
    Conexion.ConexionBaseDeDatos()
