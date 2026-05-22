import tkinter as tk
from tkinter import ttk, messagebox

from src.repositories.lista_repo import (
    obtener_pendientes_por_servicio,
    actualizar_estado
)

from src.repositories.pacientes_repo import obtener_pacientes
from src.views.formularios import abrir_formulario_tension


def abrir_enfermeria_view():

    ventana = tk.Toplevel()
    ventana.title("Enfermería")
    ventana.geometry("1000x600")
    ventana.configure(bg="#f5f6fa")

    titulo = ttk.Label(
        ventana,
        text="👩‍⚕️ Lista de pruebas de enfermería",
        style="Titulo.TLabel"
    )

    titulo.pack(pady=15)

    pacientes = obtener_pacientes()

    columnas = (
        "paciente",
        "fecha",
        "estado"
    )

    tabla = ttk.Treeview(
        ventana,
        columns=columnas,
        show="headings",
        height=12
    )

    tabla.pack(
        fill="both",
        expand=False,
        padx=10,
        pady=10
    )

    tabla.heading("paciente", text="Paciente")
    tabla.heading("fecha", text="Fecha")
    tabla.heading("estado", text="Estado")

    tabla.column("paciente", width=350)
    tabla.column("fecha", width=300)
    tabla.column("estado", width=200)

    def obtener_nombre_paciente(paciente_id):

        paciente = next(
            (
                p for p in pacientes
                if str(p["_id"]) == str(paciente_id)
            ),
            None
        )

        if paciente:
            return f"{paciente['nombre']} {paciente['apellido']}"

        return "Paciente no encontrado"

    def cargar_pruebas():

        for item in tabla.get_children():
            tabla.delete(item)

        pruebas = obtener_pendientes_por_servicio(
            "enfermeria"
        )

        # ORDENAR POR FECHA
        pruebas = sorted(
            pruebas,
            key=lambda p: p.get("fecha_hora")
        )

        for p in pruebas:

            fecha = p["fecha_hora"].strftime(
                "%d/%m/%Y %H:%M"
            )

            nombre = obtener_nombre_paciente(
                p["paciente_id"]
            )

            tabla.insert(
                "",
                "end",
                iid=p["_id"],
                values=(
                    nombre,
                    fecha,
                    p["estado"]
                )
            )

    def registrar_tension():

        selected = tabla.selection()

        if not selected:
            messagebox.showwarning(
                "Aviso",
                "Selecciona una prueba pendiente"
            )
            return

        solicitud_id = selected[0]

        pruebas = obtener_pendientes_por_servicio(
            "enfermeria"
        )

        solicitud = next(
            (
                p for p in pruebas
                if str(p["_id"]) == str(solicitud_id)
            ),
            None
        )

        if not solicitud:
            return

        paciente_id = solicitud["paciente_id"]

        def recargar_y_marcar():

            actualizar_estado(
                solicitud_id,
                "atendido"
            )

            cargar_pruebas()

        abrir_formulario_tension(
            paciente_id,
            recargar_y_marcar
        )

    def anular_prueba():

        selected = tabla.selection()

        if not selected:
            messagebox.showwarning(
                "Aviso",
                "Selecciona una prueba pendiente"
            )
            return

        solicitud_id = selected[0]

        actualizar_estado(
            solicitud_id,
            "anulado"
        )

        cargar_pruebas()

        messagebox.showinfo(
            "Correcto",
            "Prueba anulada correctamente"
        )

    frame_botones = ttk.Frame(ventana)

    frame_botones.pack(pady=15)

    ttk.Button(
        frame_botones,
        text="🩺 Registrar tensión",
        command=registrar_tension,
        width=25
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones,
        text="❌ Anular prueba",
        command=anular_prueba,
        width=25
    ).pack(side="left", padx=5)

    cargar_pruebas()