import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import uuid

from src.repositories.lista_repo import (
    obtener_lista,
    crear_solicitud,
    actualizar_estado,
    eliminar_solicitud
)
from src.repositories.pacientes_repo import obtener_pacientes


def abrir_lista_view():
    ventana = tk.Toplevel()
    ventana.title("Lista de servicios")
    ventana.geometry("1050x650")
    ventana.configure(bg="#f5f6fa")

    titulo = ttk.Label(
        ventana,
        text="📋 Lista de servicios",
        style="Titulo.TLabel"
    )
    titulo.pack(pady=15)

    pacientes = obtener_pacientes()

    frame_form = ttk.Frame(ventana)
    frame_form.pack(pady=10)

    ttk.Label(frame_form, text="Paciente").grid(row=0, column=0, padx=8, pady=6)

    nombres_pacientes = [
        f"{p.get('nombre', '')} {p.get('apellido', '')}"
        for p in pacientes
    ]

    combo_paciente = ttk.Combobox(
        frame_form,
        values=nombres_pacientes,
        state="readonly",
        width=35
    )
    combo_paciente.grid(row=0, column=1, padx=8, pady=6)

    if nombres_pacientes:
        combo_paciente.set(nombres_pacientes[0])

    ttk.Label(frame_form, text="Servicio").grid(row=1, column=0, padx=8, pady=6)

    combo_servicio = ttk.Combobox(
        frame_form,
        values=["consulta", "enfermeria"],
        state="readonly",
        width=35
    )
    combo_servicio.grid(row=1, column=1, padx=8, pady=6)
    combo_servicio.set("consulta")

    ttk.Label(
        frame_form,
        text="Fecha (dd/mm/yyyy hh:mm)"
    ).grid(row=2, column=0, padx=8, pady=6)

    entry_fecha = ttk.Entry(frame_form, width=38)
    entry_fecha.grid(row=2, column=1, padx=8, pady=6)

    columnas = ("paciente", "servicio", "fecha", "estado")

    tabla = ttk.Treeview(
        ventana,
        columns=columnas,
        show="headings"
    )
    tabla.pack(fill="both", expand=True, padx=10, pady=10)

    tabla.heading("paciente", text="Paciente")
    tabla.heading("servicio", text="Servicio")
    tabla.heading("fecha", text="Fecha")
    tabla.heading("estado", text="Estado")

    tabla.column("paciente", width=300)
    tabla.column("servicio", width=160)
    tabla.column("fecha", width=220)
    tabla.column("estado", width=160)

    def obtener_nombre_paciente(paciente_id):
        paciente = next(
            (p for p in pacientes if str(p.get("_id")) == str(paciente_id)),
            None
        )

        if paciente:
            return f"{paciente.get('nombre', '')} {paciente.get('apellido', '')}"

        return "Paciente no encontrado"

    def cargar_datos():
        for item in tabla.get_children():
            tabla.delete(item)

        solicitudes = obtener_lista()

        for s in solicitudes:
            fecha = s.get("fecha_hora", "")

            if fecha:
                fecha = fecha.strftime("%d/%m/%Y %H:%M")

            tabla.insert(
                "",
                "end",
                iid=s.get("_id", ""),
                values=(
                    obtener_nombre_paciente(s.get("paciente_id")),
                    s.get("servicio", ""),
                    fecha,
                    s.get("estado", "")
                )
            )

    def crear():
        nombre_paciente = combo_paciente.get()
        servicio = combo_servicio.get()
        fecha_texto = entry_fecha.get().strip()

        if not nombre_paciente or not servicio or not fecha_texto:
            messagebox.showerror("Error", "Completa todos los campos")
            return

        try:
            fecha_dt = datetime.strptime(fecha_texto, "%d/%m/%Y %H:%M")
        except ValueError:
            messagebox.showerror("Error", "La fecha debe tener formato dd/mm/yyyy hh:mm")
            return

        paciente = next(
            (
                p for p in pacientes
                if f"{p.get('nombre', '')} {p.get('apellido', '')}" == nombre_paciente
            ),
            None
        )

        if not paciente:
            messagebox.showerror("Error", "Paciente no encontrado")
            return

        nueva_solicitud = {
            "_id": str(uuid.uuid4()),
            "paciente_id": paciente["_id"],
            "fecha_hora": fecha_dt,
            "servicio": servicio,
            "estado": "pendiente"
        }

        crear_solicitud(nueva_solicitud)
        entry_fecha.delete(0, tk.END)
        cargar_datos()

        messagebox.showinfo("Correcto", "Solicitud creada correctamente")

    def marcar_atendido():
        selected = tabla.selection()

        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una solicitud")
            return

        solicitud_id = selected[0]
        actualizar_estado(solicitud_id, "atendido")
        cargar_datos()

        messagebox.showinfo("Correcto", "Solicitud marcada como atendida")

    def marcar_anulado():
        selected = tabla.selection()

        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una solicitud")
            return

        solicitud_id = selected[0]
        actualizar_estado(solicitud_id, "anulado")
        cargar_datos()

        messagebox.showinfo("Correcto", "Solicitud anulada")

    def borrar_solicitud():
        selected = tabla.selection()

        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una solicitud")
            return

        solicitud_id = selected[0]

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Eliminar esta solicitud?"
        )

        if confirmar:
            eliminar_solicitud(solicitud_id)
            cargar_datos()
            messagebox.showinfo("Correcto", "Solicitud eliminada")

    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=12)

    ttk.Button(
        frame_botones,
        text="➕ Crear solicitud",
        command=crear,
        width=25
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones,
        text="✅ Marcar atendido",
        command=marcar_atendido,
        width=25
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones,
        text="❌ Anular",
        command=marcar_anulado,
        width=18
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones,
        text="🗑 Eliminar",
        command=borrar_solicitud,
        width=18
    ).pack(side="left", padx=5)

    cargar_datos()