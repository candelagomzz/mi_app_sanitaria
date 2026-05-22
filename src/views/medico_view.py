import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
import uuid

from src.repositories.lista_repo import (
    obtener_pendientes_por_servicio,
    crear_solicitud,
    actualizar_estado
)

from src.repositories.pacientes_repo import obtener_pacientes
from src.repositories.tensiones_repo import obtener_tensiones_por_paciente


def abrir_medico_view():
    ventana = tk.Toplevel()
    ventana.title("Consulta médica")
    ventana.geometry("1150x620")
    ventana.configure(bg="#f5f6fa")

    titulo = ttk.Label(
        ventana,
        text="👨‍⚕️ Consulta médica",
        style="Titulo.TLabel"
    )
    titulo.pack(pady=10)

    pacientes = obtener_pacientes()

    frame_principal = ttk.Frame(ventana)
    frame_principal.pack(fill="x", padx=10, pady=5)

    # -------------------------
    # CONSULTAS PENDIENTES
    # -------------------------

    frame_consultas = ttk.Frame(frame_principal)
    frame_consultas.pack(side="left", fill="both", expand=True, padx=5)

    ttk.Label(
        frame_consultas,
        text="Consultas pendientes",
        font=("Segoe UI", 11, "bold")
    ).pack(pady=5)

    columnas_consulta = ("paciente", "fecha", "estado")

    tabla_consultas = ttk.Treeview(
        frame_consultas,
        columns=columnas_consulta,
        show="headings",
        height=8
    )
    tabla_consultas.pack(fill="x", expand=False)

    tabla_consultas.heading("paciente", text="Paciente")
    tabla_consultas.heading("fecha", text="Fecha")
    tabla_consultas.heading("estado", text="Estado")

    tabla_consultas.column("paciente", width=230)
    tabla_consultas.column("fecha", width=220)
    tabla_consultas.column("estado", width=150)

    # -------------------------
    # HISTÓRICO TENSIONES
    # -------------------------

    frame_historico = ttk.Frame(frame_principal)
    frame_historico.pack(side="right", fill="both", expand=True, padx=5)

    ttk.Label(
        frame_historico,
        text="Histórico de tensiones",
        font=("Segoe UI", 11, "bold")
    ).pack(pady=5)

    columnas_tension = ("fecha", "sistolica", "diastolica", "valoracion")

    tabla_tensiones = ttk.Treeview(
        frame_historico,
        columns=columnas_tension,
        show="headings",
        height=8
    )
    tabla_tensiones.pack(fill="x", expand=False)

    tabla_tensiones.heading("fecha", text="Fecha")
    tabla_tensiones.heading("sistolica", text="Sistólica")
    tabla_tensiones.heading("diastolica", text="Diastólica")
    tabla_tensiones.heading("valoracion", text="Valoración")

    tabla_tensiones.column("fecha", width=170)
    tabla_tensiones.column("sistolica", width=100)
    tabla_tensiones.column("diastolica", width=100)
    tabla_tensiones.column("valoracion", width=220)

    # -------------------------
    # SOLICITUD DE TOMAS
    # -------------------------

    frame_recurrente = ttk.Frame(ventana)
    frame_recurrente.pack(pady=15)

    ttk.Label(
        frame_recurrente,
        text="Solicitud de tomas de tensión",
        font=("Segoe UI", 11, "bold")
    ).grid(row=0, column=0, columnspan=4, pady=(0, 8))

    ttk.Label(frame_recurrente, text="Tipo:").grid(row=1, column=0, padx=8, pady=5)

    combo_tipo = ttk.Combobox(
        frame_recurrente,
        values=["unica", "diaria", "semanal"],
        state="readonly",
        width=18
    )
    combo_tipo.grid(row=1, column=1, padx=8, pady=5)
    combo_tipo.set("unica")

    ttk.Label(frame_recurrente, text="Repeticiones:").grid(row=1, column=2, padx=8, pady=5)

    entry_repeticiones = ttk.Entry(frame_recurrente, width=8)
    entry_repeticiones.grid(row=1, column=3, padx=8, pady=5)
    entry_repeticiones.insert(0, "1")

    # -------------------------
    # FUNCIONES
    # -------------------------

    def obtener_nombre_paciente(paciente_id):
        paciente = next(
            (p for p in pacientes if str(p["_id"]) == str(paciente_id)),
            None
        )

        if paciente:
            return f"{paciente['nombre']} {paciente['apellido']}"

        return "Paciente no encontrado"

    def cargar_consultas():
        for item in tabla_consultas.get_children():
            tabla_consultas.delete(item)

        consultas = obtener_pendientes_por_servicio("consulta")

        consultas = sorted(
            consultas,
            key=lambda c: c.get("fecha_hora")
        )

        for c in consultas:
            fecha = c["fecha_hora"].strftime("%d/%m/%Y %H:%M")
            nombre = obtener_nombre_paciente(c["paciente_id"])

            tabla_consultas.insert(
                "",
                "end",
                iid=c["_id"],
                values=(nombre, fecha, c["estado"])
            )

    def cargar_historico(event=None):
        for item in tabla_tensiones.get_children():
            tabla_tensiones.delete(item)

        selected = tabla_consultas.selection()

        if not selected:
            return

        solicitud_id = selected[0]
        consultas = obtener_pendientes_por_servicio("consulta")

        solicitud = next(
            (c for c in consultas if str(c["_id"]) == str(solicitud_id)),
            None
        )

        if not solicitud:
            return

        paciente_id = solicitud["paciente_id"]
        tensiones = obtener_tensiones_por_paciente(paciente_id)

        tensiones = sorted(
            tensiones,
            key=lambda t: t.get("fecha")
        )

        for t in tensiones:
            fecha = t.get("fecha", "")

            if fecha:
                fecha = fecha.strftime("%d/%m/%Y %H:%M")

            valores = t.get("valores", {})

            tabla_tensiones.insert(
                "",
                "end",
                values=(
                    fecha,
                    valores.get("sistolica", ""),
                    valores.get("diastolica", ""),
                    t.get("valoracion", "")
                )
            )

    def solicitar_toma():
        selected = tabla_consultas.selection()

        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una consulta")
            return

        solicitud_id = selected[0]
        consultas = obtener_pendientes_por_servicio("consulta")

        solicitud = next(
            (c for c in consultas if str(c["_id"]) == str(solicitud_id)),
            None
        )

        if not solicitud:
            return

        paciente_id = solicitud["paciente_id"]
        tipo = combo_tipo.get()

        try:
            repeticiones = int(entry_repeticiones.get().strip())

            if repeticiones <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Las repeticiones deben ser un número positivo"
            )
            return

        fecha_base = datetime.now()

        for i in range(repeticiones):
            if tipo == "diaria":
                fecha_programada = fecha_base + timedelta(days=i)
            elif tipo == "semanal":
                fecha_programada = fecha_base + timedelta(weeks=i)
            else:
                fecha_programada = fecha_base

            nueva_solicitud = {
                "_id": str(uuid.uuid4()),
                "paciente_id": paciente_id,
                "fecha_hora": fecha_programada,
                "servicio": "enfermeria",
                "estado": "pendiente"
            }

            crear_solicitud(nueva_solicitud)

        messagebox.showinfo(
            "Correcto",
            f"Se han creado {repeticiones} solicitud/es de enfermería"
        )

    def marcar_consulta_atendida():
        selected = tabla_consultas.selection()

        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una consulta")
            return

        solicitud_id = selected[0]
        actualizar_estado(solicitud_id, "atendido")

        cargar_consultas()

        for item in tabla_tensiones.get_children():
            tabla_tensiones.delete(item)

        messagebox.showinfo(
            "Correcto",
            "Consulta marcada como atendida"
        )

    # -------------------------
    # BOTONES
    # -------------------------

    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=10)

    ttk.Button(
        frame_botones,
        text="🩺 Solicitar toma tensión",
        command=solicitar_toma,
        width=30
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones,
        text="✅ Marcar consulta atendida",
        command=marcar_consulta_atendida,
        width=30
    ).pack(side="left", padx=5)

    tabla_consultas.bind("<<TreeviewSelect>>", cargar_historico)

    cargar_consultas()