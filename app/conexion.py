# from flask_mysql_connector import MySQL

# # -------------------------------------- #
# # CONEXION BASE DE DATOS
# # -------------------------------------- #

# class f_ConecxionBD:
#     def __init__(self, app =None):
        
#         self.mysql = None
        
#         if app:
#             self.init_app(app)
        
#     def init_app(self, app):
 
#         app.config['MYSQL_USER'] = 'root'
#         app.config['MYSQL_PASSWORD'] = ''     # ← cambia esto
#         app.config['MYSQL_DATABASE'] = 'proyecto_0001'   # ← cambia esto
#         app.config['MYSQL_HOST'] = 'localhost'

#         self.mysql = MySQL(app)

# -------------------------------------- #
# CLASE PARA MANEJAR LA CONEXIÓN
# -------------------------------------- #
# conexion.py
import mysql.connector
from mysql.connector import Error

class f_ConecxionBD:
    def __init__(self):
        self.connection = None

    def conectar(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='proyecto_0001',
                port=3306
            )
            if self.connection.is_connected():
                print("✅ Conexión exitosa a MySQL")
        except Error as e:
            print(f"❌ Error al conectar a MySQL: {e}")

