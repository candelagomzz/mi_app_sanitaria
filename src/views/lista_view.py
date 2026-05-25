import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


def abrir_lista_view(lista_ctrl, pacientes_ctrl):
    ventana = tk.Toplevel()
    ventana.title("Lista de servicios")
    ventana.geometry("1050x650")
    ventana.configure(bg="#f5f6fa")

    ttk.Label(
        ventana, text="📋 Lista de servicios", style="Titulo.TLabel"
    ).pack(pady=15)

    pacientes = pacientes_ctrl.listar_pacientes()

    frame_form = ttk.Frame(ventana)
    frame_form.pack(pady=10)

    ttk.Label(frame_form, text="Paciente").grid(row=0, column=0, padx=8, pady=6)

    nombres_pacientes = [
        f"{p.get('nombre', '')} {p.get('apellido', '')}" for p in pacientes
    ]
    combo_paciente = ttk.Combobox(
        frame_form, values=nombres_pacientes, state="readonly", width=35
    )
    combo_paciente.grid(row=0, column=1, padx=8, pady=6)
    if nombres_pacientes:
        combo_paciente.set(nombres_pacientes[0])

    ttk.Label(frame_form, text="Servicio").grid(row=1, column=0, padx=8, pady=6)
    combo_servicio = ttk.Combobox(
        frame_form, values=["consulta", "enfermeria"], state="readonly", width=35
    )
    combo_servicio.grid(row=1, column=1, padx=8, pady=6)
    combo_servicio.set("consulta")

    ttk.Label(frame_form, text="Fecha (dd/mm/yyyy hh:mm)").grid(row=2, column=0, padx=8, pady=6)
    entry_fecha = ttk.Entry(frame_form, width=38)
    entry_fecha.grid(row=2, column=1, padx=8, pady=6)

    columnas = ("paciente", "servicio", "fecha", "estado")
    tabla = ttk.Treeview(ventana, columns=columnas, show="headings")
    tabla.pack(fill="both", expand=True, padx=10, pady=10)

    tabla.heading("paciente", text="Paciente")
    tabla.heading("servicio", text="Servicio")
    tabla.heading("fecha", text="Fecha")
    tabla.heading("estado", text="Estado")

    tabla.column("paciente", width=300)
    tabla.column("servicio", width=160)
    tabla.column("fecha", width=220)
    tabla.column("estado", width=160)

    def nombre_paciente(paciente_id):
        p = next((p for p in pacientes if str(p.get("_id")) == str(paciente_id)), None)
        return f"{p['nombre']} {p['apellido']}" if p else "—"

    def cargar_datos():
        for item in tabla.get_children():
            tabla.delete(item)
        for s in lista_ctrl.listar():
            fecha = s.get("fecha_hora", "")
            if fecha:
                fecha = fecha.strftime("%d/%m/%Y %H:%M")
            tabla.insert("", "end", iid=s.get("_id", ""), values=(
                nombre_paciente(s.get("paciente_id")),
                s.get("servicio", ""),
                fecha,
                s.get("estado", "")
            ))

    def crear():
        nombre = combo_paciente.get()
        servicio = combo_servicio.get()
        fecha_texto = entry_fecha.get().strip()

        if not nombre or not servicio or not fecha_texto:
            messagebox.showerror("Error", "Completa todos los campos")
            return

        try:
            fecha_dt = datetime.strptime(fecha_texto, "%d/%m/%Y %H:%M")
        except ValueError:
            messagebox.showerror("Error", "La fecha debe tener formato dd/mm/yyyy hh:mm")
            return

        paciente = next(
            (p for p in pacientes
             if f"{p.get('nombre', '')} {p.get('apellido', '')}" == nombre),
            None
        )
        if not paciente:
            messagebox.showerror("Error", "Paciente no encontrado")
            return

        lista_ctrl.crear_solicitud(paciente["_id"], fecha_dt, servicio)
        entry_fecha.delete(0, tk.END)
        cargar_datos()
        messagebox.showinfo("Correcto", "Solicitud creada correctamente")

    def cambiar_estado(nuevo_estado):
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una solicitud")
            return
        lista_ctrl.cambiar_estado(selected[0], nuevo_estado)
        cargar_datos()

    def borrar():
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una solicitud")
            return
        if messagebox.askyesno("Confirmar", "¿Eliminar esta solicitud?"):
            lista_ctrl.eliminar_solicitud(selected[0])
            cargar_datos()
            messagebox.showinfo("Correcto", "Solicitud eliminada")

    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=12)

    ttk.Button(frame_botones, text="➕ Crear solicitud", command=crear, width=25).pack(side="left", padx=5)
    ttk.Button(frame_botones, text="✅ Marcar atendido",
               command=lambda: cambiar_estado("atendido"), width=25).pack(side="left", padx=5)
    ttk.Button(frame_botones, text="❌ Anular",
               command=lambda: cambiar_estado("anulado"), width=18).pack(side="left", padx=5)
    ttk.Button(frame_botones, text="🗑 Eliminar", command=borrar, width=18).pack(side="left", padx=5)

    cargar_datos()