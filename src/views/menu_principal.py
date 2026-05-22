import tkinter as tk
from tkinter import ttk
from src.views.estadisticas_view import abrir_estadisticas
from src.views.pacientes_view import abrir_ventana_pacientes
from src.views.lista_view import abrir_lista_view
from src.views.enfermeria_view import abrir_enfermeria_view
from src.views.medico_view import abrir_medico_view

def crear_menu_principal(root):

    # Fondo principal
    root.configure(bg="#dfe6f3")

    # Tarjeta central
    frame = tk.Frame(
        root,
        bg="#f7f9fc",
        padx=60,
        pady=50,
        highlightbackground="#c8d6e5",
        highlightthickness=2
    )

    frame.place(relx=0.5, rely=0.5, anchor="center")

    # Icono medicina
    icono = tk.Label(
        frame,
        text="🩺",
        font=("Segoe UI Emoji", 50),
        bg="#f7f9fc"
    )
    icono.pack(pady=(0, 10))

    # Título
    titulo = ttk.Label(
        frame,
        text="App Sanitaria",
        style="Titulo.TLabel"
    )
    titulo.pack(pady=10)

    # Subtítulo
    subtitulo = ttk.Label(
        frame,
        text="Gestión clínica de pacientes y tensiones",
        background="#f7f9fc",
        font=("Segoe UI", 12)
    )
    subtitulo.pack(pady=(0, 30))
  

    # Botón pacientes
    btn_pacientes = ttk.Button(
        frame,
        text="👥 Pacientes",
        command=abrir_ventana_pacientes
    )

    btn_pacientes.pack(fill="x", pady=10)
    btn_estadisticas = ttk.Button(
        frame,
        text="📊 Estadísticas",
        width=30,
        command=abrir_estadisticas
)

    btn_estadisticas.pack(pady=10)

    #Botón médicos
    btn_medico = ttk.Button(
    frame,
    text="👨‍⚕️ Médico",
    command=abrir_medico_view
)
    btn_medico.pack(fill="x", pady=10)

    #Botón enfermería
    btn_enfermeria = ttk.Button(
    frame,
    text="👩‍⚕️ Enfermería",
    command=abrir_enfermeria_view
)

    btn_enfermeria.pack(fill="x", pady=10)

    # Botón lista
    btn_lista = ttk.Button(
    frame,
    text="📋 Lista servicios",
    command=abrir_lista_view
)

    btn_lista.pack(fill="x", pady=10)

    # Botón salir
    btn_salir = ttk.Button(
        frame,
        text="✖ Salir",
        command=root.destroy
    )

    btn_salir.pack(fill="x", pady=10)

    # Texto abajo
    footer = tk.Label(
        root,
        text="Sistema clínico • MongoDB • Tkinter",
        font=("Segoe UI", 9),
        bg="#dfe6f3",
        fg="#636e72"
    )

    footer.pack(side="bottom", pady=15)

    