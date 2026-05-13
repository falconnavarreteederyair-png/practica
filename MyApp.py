from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.menu import MDDropdownMenu

from kivymd.uix.label import MDLabel
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.toolbar import MDTopAppBar


class MyApp(MDApp):
    def build(self):
        self.screen = MDScreen()

        layout = BoxLayout(orientation="vertical")

        # Botón del menú (icono en toolbar)
        menu_items = [
            {"text": "Opción 1", "on_release": lambda x="Opción 1": self.menu_callback(x)},
            {"text": "Opción 2", "on_release": lambda x="Opción 2": self.menu_callback(x)},
            {"text": "Opción 3", "on_release": lambda x="Opción 3": self.menu_callback(x)},
        ]

        # Toolbar moderna
        self.toolbar = MDTopAppBar(
            title="Mi aplicación",
            left_action_items=[["menu", self.open_menu]],
            right_action_items=[["cog", lambda x: print("Configuración")]],
        )

        # Menú desplegable (ahora sí con caller)
        self.menu = MDDropdownMenu(
            caller=self.toolbar,
            items=menu_items,
            width_mult=3,
        )

        # Contenido
        label = MDLabel(
            text="Bienvenido a mi aplicación",
            halign="center",
        )

        layout.add_widget(self.toolbar)
        layout.add_widget(label)

        self.screen.add_widget(layout)

        return self.screen

    def open_menu(self, *args):
        self.menu.open()

    def menu_callback(self, text):
        print(f"Seleccionaste: {text}")
        self.menu.dismiss()


if __name__ == "__main__":
    MyApp().run()