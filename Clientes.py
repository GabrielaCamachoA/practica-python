from Conexion import *

class Clientes:
    
    def mostrarClientes():
        try:
            cone = Conexion.ConexionBaseDeDatos()
            cursor= cone.cursor()
            cursor.execute("select * from usuarios;")
            miResultado = cursor.fetchall()
            cone.commit()
            cone.close()
            
            return miResultado
        except mysql.connector.Error as error:
            print("Error de mostrar datos".format(error))
    def IngresarClientes(nombres, apellidos, sexo):
        try:
            cone = Conexion.ConexionBaseDeDatos()
            cursor= cone.cursor()
            sql = "insert into usuarios values(null,%s,%s,%s)"
            #la variable de los valores tiene que ser una tupla
            #com minima expresion es:(valor,) la coma hace que sea una tupla
            
            valores = (nombres,apellidos,sexo)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount,"Registro ingresado")
            cone.close()
            
            
        except mysql.connector.Error as error:
            print("Error de ingreso de datos".format(error))
    
    def modificarClientes(idUsuario,nombres, apellidos, sexo):
        try:
            cone = Conexion.ConexionBaseDeDatos()
            cursor= cone.cursor()
            sql = "UPDATE usuarios SET usuarios.nombres = %s, usuarios.apellidos=%s, usuarios.sexo=%s Where usuarios.id = %s;"
           
            valores = (nombres,apellidos,sexo, idUsuario)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount,"Registro Actualizado")
            cone.close()
            
            
        except mysql.connector.Error as error:
            print("Error de actualizacion de datos {}".format(error))
    
    def EliminarClientes(idUsuario):
        try:
            cone = Conexion.ConexionBaseDeDatos()
            cursor= cone.cursor()
            sql = "DELETE from usuarios WHERE usuarios.id=%s;"
           
            valores = (idUsuario,)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount,"Registro eliminado")
            cone.close()
            
            
        except mysql.connector.Error as error:
            print("Error al eliminar datos {}".format(error))
    