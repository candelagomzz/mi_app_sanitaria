import tkinter as tk
from tkinter import ttk

from src.views.estadisticas_view import abrir_estadisticas
from src.views.pacientes_view import abrir_ventana_pacientes
from src.views.lista_view import abrir_lista_view
from src.views.enfermeria_view import abrir_enfermeria_view
from src.views.medico_view import abrir_medico_view


def crear_menu_principal(root, pacientes_ctrl, tensiones_ctrl, lista_ctrl):
    root.configure(bg="#dfe6f3")

    frame = tk.Frame(
        root, bg="#f7f9fc", padx=60, pady=50,
        highlightbackground="#c8d6e5", highlightthickness=2
    )
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(frame, text="🩺", font=("Segoe UI Emoji", 50), bg="#f7f9fc").pack(pady=(0, 10))

    ttk.Label(frame, text="App Sanitaria", style="Titulo.TLabel").pack(pady=10)

    ttk.Label(
        frame,
        text="Gestión clínica de pacientes y tensiones",
        background="#f7f9fc",
        font=("Segoe UI", 12)
    ).pack(pady=(0, 30))

    ttk.Button(
        frame, text="👥 Pacientes",
        command=lambda: abrir_ventana_pacientes(pacientes_ctrl, tensiones_ctrl)
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame, text="📊 Estadísticas", width=30,
        command=lambda: abrir_estadisticas(pacientes_ctrl, tensiones_ctrl)
    ).pack(pady=10)

    ttk.Button(
        frame, text="👨‍⚕️ Médico",
        command=lambda: abrir_medico_view(lista_ctrl, pacientes_ctrl, tensiones_ctrl)
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame, text="👩‍⚕️ Enfermería",
        command=lambda: abrir_enfermeria_view(lista_ctrl, pacientes_ctrl, tensiones_ctrl)
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame, text="📋 Lista servicios",
        command=lambda: abrir_lista_view(lista_ctrl, pacientes_ctrl)
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame, text="✖ Salir", command=root.destroy
    ).pack(fill="x", pady=10)

    tk.Label(
        root,
        text="Sistema clínico • MongoDB • Tkinter",
        font=("Segoe UI", 9),
        bg="#dfe6f3",
        fg="#636e72"
    ).pack(side="bottom", pady=15)