import tkinter as tk
from tkinter import ttk


def abrir_estadisticas(pacientes_ctrl, tensiones_ctrl):
    ventana = tk.Toplevel()
    ventana.title("Estadísticas clínicas")
    ventana.geometry("500x500")
    ventana.configure(bg="#f5f6fa")

    pacientes = pacientes_ctrl.listar_pacientes()
    tensiones = tensiones_ctrl.listar_tensiones()

    total_pacientes = len(pacientes)
    total_tensiones = len(tensiones)

    # Usa el campo booleano valor_en_rango en lugar de buscar texto libre
    fuera_de_rango = sum(1 for t in tensiones if not t.get("valor_en_rango", True))
    en_rango = total_tensiones - fuera_de_rango

    ttk.Label(
        ventana,
        text="📊 Estadísticas clínicas",
        style="Titulo.TLabel"
    ).pack(pady=20)

    stats = [
        ("👥 Pacientes registrados", total_pacientes, "#dff9fb"),
        ("🩺 Tensiones registradas", total_tensiones, "#c7ecee"),
        ("✅ Tensiones en rango", en_rango, "#d4edda"),
        ("⚠️ Tensiones fuera de rango", fuera_de_rango, "#f8d7da"),
    ]

    for texto, valor, color in stats:
        card = tk.Frame(ventana, bg=color, padx=20, pady=15)
        card.pack(pady=10, padx=40, fill="x")
        tk.Label(
            card,
            text=f"{texto}: {valor}",
            font=("Segoe UI", 14, "bold"),
            bg=color,
            fg="#2f3640"
        ).pack()