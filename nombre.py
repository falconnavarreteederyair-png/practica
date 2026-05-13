import sqlite3
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivymd.app import MDApp

KV = '''
ScreenManager:
    PantallaInicio:
    PantallaResultado:

<PantallaInicio>:
    name: "inicio"
    MDBoxLayout:
        orientation: "vertical"
        padding: 40
        spacing: 20

        MDLabel:
            text: "Registro en Base de Datos"
            halign: "center"
            font_style: "H4"

        MDTextField:
            id: nombre
            hint_text: "Ingresa tu nombre"

        MDTextField:
            id: edad
            hint_text: "Ingresa tu edad"
            input_filter: "int"

        MDRaisedButton:
            text: "Guardar y Enviar"
            pos_hint: {"center_x": 0.5}
            on_release: app.procesar_datos()

<PantallaResultado>:
    name: "resultado"
    MDBoxLayout:
        orientation: "vertical"
        padding: 40
        spacing: 20

        MDLabel:
            id: mensaje
            text: ""
            halign: "center"

        MDRaisedButton:
            text: "Volver"
            pos_hint: {"center_x": 0.5}
            on_release: app.volver_inicio()
'''

class PantallaInicio(Screen):
    pass

class PantallaResultado(Screen):
    pass

class MiApp(MDApp):
    def build(self):
        self.crear_tabla() # Creamos la BD al iniciar
        return Builder.load_string(KV)


    
    def crear_tabla(self):
        """Crea el archivo de BD y la tabla si no existen."""
        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                edad INTEGER NOT NULL,
                categoria TEXT NOT NULL
            )
        ''')
        conexion.commit()
        conexion.close()

    def guardar_en_db(self, nombre, edad, categoria):
        """Inserta un nuevo registro en SQLite."""
        try:
            conexion = sqlite3.connect("usuarios.db")
            cursor = conexion.cursor()
            cursor.execute(
                "INSERT INTO usuarios (nombre, edad, categoria) VALUES (?, ?, ?)",
                (nombre, int(edad), categoria)
            )
            conexion.commit()
            conexion.close()
            print("Datos guardados con éxito en la BD")
        except Exception as e:
            print(f"Error al guardar: {e}")


    def validar_datos(self, nombre, edad):
        if not nombre.strip():
            return False, "El nombre es obligatorio"
        if not edad.isdigit() or int(edad) <= 0:
            return False, "Edad inválida"
        return True, ""

    def clasificar_edad(self, edad):
        edad = int(edad)
        if edad < 12: return "niño"
        elif edad < 18: return "adolescente"
        elif edad < 60: return "adulto"
        else: return "adulto mayor"

    def procesar_datos(self):
        pantalla = self.root.get_screen("inicio")
        nombre = pantalla.ids.nombre.text
        edad = pantalla.ids.edad.text

        valido, mensaje_error = self.validar_datos(nombre, edad)

        if not valido:
            pantalla.ids.nombre.error = True
            pantalla.ids.nombre.helper_text = mensaje_error
            return

        categoria = self.clasificar_edad(edad)
        
        # Guardamos en la Base de Datos en lugar del TXT
        self.guardar_en_db(nombre, edad, categoria)

        mensaje = f"Guardado: {nombre}\nCategoría: {categoria.capitalize()}"
        
        pantalla_resultado = self.root.get_screen("resultado")
        pantalla_resultado.ids.mensaje.text = mensaje
        self.root.current = "resultado"

    def volver_inicio(self):
        self.root.current = "inicio"
        # Limpiar campos al volver
        self.root.get_screen("inicio").ids.nombre.text = ""
        self.root.get_screen("inicio").ids.edad.text = ""

if __name__ == "__main__":
    MiApp().run()