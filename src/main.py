import tkinter as tk

from src.configuracion.estilos import aplicar_estilos

from src.services import pacientes_service, tensiones_service, lista_service

from src.controllers.pacientes_controller import PacientesController
from src.controllers.tensiones_controller import TensionesController
from src.controllers.lista_controller import ListaController

from src.views.menu_principal import crear_menu_principal


def main():
    # Inyección de dependencias: se instancian los controllers
    # pasándoles los módulos de servicio correspondientes.
    pacientes_ctrl = PacientesController(pacientes_service)
    tensiones_ctrl = TensionesController(tensiones_service)
    lista_ctrl = ListaController(lista_service)

    root = tk.Tk()
    root.title("App Sanitaria")
    root.geometry("1200x700")

    aplicar_estilos(root)

    crear_menu_principal(root, pacientes_ctrl, tensiones_ctrl, lista_ctrl)

    root.mainloop()


if __name__ == "__main__":
    main()