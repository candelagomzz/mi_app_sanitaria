import tkinter as tk
from tkinter import ttk

from src.repositories.pacientes_repo import obtener_pacientes
from src.repositories.tensiones_repo import obtener_tensiones


def abrir_estadisticas():

    ventana = tk.Toplevel()
    ventana.title("Estadísticas clínicas")
    ventana.geometry("500x500")
    ventana.configure(bg="#f5f6fa")

    pacientes = obtener_pacientes()
    tensiones = obtener_tensiones()

    total_pacientes = len(pacientes)
    total_tensiones = len(tensiones)

    hipertensos = sum(
        1 for t in tensiones
        if "hipertensión" in t.get("valoracion", "").lower()
    )

    hipotensos = sum(
        1 for t in tensiones
        if "hipotensión" in t.get("valoracion", "").lower()
    )

    titulo = ttk.Label(
        ventana,
        text="📊 Estadísticas clínicas",
        style="Titulo.TLabel"
    )

    titulo.pack(pady=20)

    stats = [
        ("👥 Pacientes registrados", total_pacientes, "#dff9fb"),
        ("🩺 Tensiones registradas", total_tensiones, "#c7ecee"),
        ("❤️ Casos de hipertensión", hipertensos, "#ffcccc"),
        ("💙 Casos de hipotensión", hipotensos, "#d6eaff")
    ]

    for texto, valor, color in stats:

        card = tk.Frame(
            ventana,
            bg=color,
            padx=20,
            pady=15
        )

        card.pack(pady=10, padx=40, fill="x")

        lbl = tk.Label(
            card,
            text=f"{texto}: {valor}",
            font=("Segoe UI", 14, "bold"),
            bg=color,
            fg="#2f3640"
        )

        lbl.pack()