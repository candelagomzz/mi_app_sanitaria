import tkinter as tk

from src.views.menu_principal import crear_menu_principal
from src.configuracion.estilos import aplicar_estilos


def main():
    root = tk.Tk()

    root.title("App Sanitaria")
    root.geometry("1200x700")

    aplicar_estilos(root)

    crear_menu_principal(root)

    root.mainloop()


if __name__ == "__main__":
    main()