import tkinter as tk
from tkinter import ttk, messagebox

from src.views.formularios import abrir_formulario_tension


def abrir_enfermeria_view(lista_ctrl, pacientes_ctrl, tensiones_ctrl):
    ventana = tk.Toplevel()
    ventana.title("Enfermería")
    ventana.geometry("1000x600")
    ventana.configure(bg="#f5f6fa")

    ttk.Label(
        ventana,
        text="👩‍⚕️ Lista de pruebas de enfermería",
        style="Titulo.TLabel"
    ).pack(pady=15)

    pacientes = pacientes_ctrl.listar_pacientes()

    columnas = ("paciente", "fecha", "estado")
    tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=12)
    tabla.pack(fill="both", expand=False, padx=10, pady=10)

    tabla.heading("paciente", text="Paciente")
    tabla.heading("fecha", text="Fecha")
    tabla.heading("estado", text="Estado")

    tabla.column("paciente", width=350)
    tabla.column("fecha", width=300)
    tabla.column("estado", width=200)

    def nombre_paciente(paciente_id):
        p = next((p for p in pacientes if str(p["_id"]) == str(paciente_id)), None)
        return f"{p['nombre']} {p['apellido']}" if p else "—"

    def cargar_pruebas():
        for item in tabla.get_children():
            tabla.delete(item)
        pruebas = sorted(
            lista_ctrl.listar_pendientes("enfermeria"),
            key=lambda p: p.get("fecha_hora")
        )
        for p in pruebas:
            fecha = p["fecha_hora"].strftime("%d/%m/%Y %H:%M")
            tabla.insert("", "end", iid=p["_id"], values=(
                nombre_paciente(p["paciente_id"]),
                fecha,
                p["estado"]
            ))

    def registrar_tension():
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una prueba pendiente")
            return

        solicitud_id = selected[0]
        solicitud = lista_ctrl.listar_pendientes("enfermeria")
        solicitud = next(
            (p for p in solicitud if str(p["_id"]) == str(solicitud_id)), None
        )
        if not solicitud:
            return

        paciente_id = solicitud["paciente_id"]

        def tras_guardar():
            lista_ctrl.cambiar_estado(solicitud_id, "atendido")
            cargar_pruebas()

        abrir_formulario_tension(tensiones_ctrl, paciente_id, tras_guardar)

    def anular_prueba():
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una prueba pendiente")
            return
        lista_ctrl.cambiar_estado(selected[0], "anulado")
        cargar_pruebas()
        messagebox.showinfo("Correcto", "Prueba anulada correctamente")

    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=15)

    ttk.Button(
        frame_botones, text="🩺 Registrar tensión",
        command=registrar_tension, width=25
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones, text="❌ Anular prueba",
        command=anular_prueba, width=25
    ).pack(side="left", padx=5)

    cargar_pruebas()