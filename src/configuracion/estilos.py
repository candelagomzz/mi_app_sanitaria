from tkinter import ttk


def aplicar_estilos(root):

    style = ttk.Style(root)

    # Tema moderno
    style.theme_use("clam")

    # Fondo general
    root.configure(bg="#dfe6f3")

    # Frames
    style.configure(
        "TFrame",
        background="#dfe6f3"
    )

    # Labels normales
    style.configure(
        "TLabel",
        background="#dfe6f3",
        foreground="#2f3640",
        font=("Segoe UI", 11)
    )

    # Títulos grandes
    style.configure(
        "Titulo.TLabel",
        background="#dfe6f3",
        foreground="#1e3c72",
        font=("Segoe UI", 28, "bold")
    )

    # Botones
    style.configure(
        "TButton",
        font=("Segoe UI", 11, "bold"),
        padding=12,
        background="#40739e",
        foreground="white",
        borderwidth=0
    )

    # Hover botones
    style.map(
        "TButton",
        background=[
            ("active", "#487eb0")
        ],
        foreground=[
            ("active", "white")
        ]
    )

    # Tabla
    style.configure(
        "Treeview",
        background="white",
        foreground="#2f3640",
        fieldbackground="white",
        rowheight=34,
        font=("Segoe UI", 10),
        bordercolor="#dcdde1",
        borderwidth=1
    )

    # Cabecera tabla
    style.configure(
        "Treeview.Heading",
        background="#273c75",
        foreground="white",
        font=("Segoe UI", 11, "bold"),
        padding=8
    )

    # Fila seleccionada
    style.map(
        "Treeview",
        background=[("selected", "#5f7ea3")]
    )