import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


def abrir_formulario_paciente(pacientes_ctrl, callback_recargar=None, paciente_id=None):
    ventana = tk.Toplevel()
    ventana.title("Editar paciente" if paciente_id else "Nuevo paciente")
    ventana.geometry("420x360")
    ventana.configure(bg="#f5f6fa")

    ttk.Label(ventana, text="Nombre").pack(pady=5)
    entry_nombre = ttk.Entry(ventana, width=30)
    entry_nombre.pack()

    ttk.Label(ventana, text="Apellido").pack(pady=5)
    entry_apellido = ttk.Entry(ventana, width=30)
    entry_apellido.pack()

    ttk.Label(ventana, text="Género").pack(pady=5)
    combo_genero = ttk.Combobox(
        ventana,
        values=["male", "female", "other", "unknown"],
        state="readonly",
        width=27
    )
    combo_genero.pack()
    combo_genero.set("male")

    ttk.Label(ventana, text="Fecha nacimiento (dd/mm/yyyy)").pack(pady=5)
    entry_fecha = ttk.Entry(ventana, width=30)
    entry_fecha.pack()

    if paciente_id:
        paciente = pacientes_ctrl.obtener_paciente(paciente_id)
        if paciente:
            entry_nombre.insert(0, paciente.get("nombre", ""))
            entry_apellido.insert(0, paciente.get("apellido", ""))
            combo_genero.set(paciente.get("género", "unknown"))
            fecha = paciente.get("fechaNacimiento")
            if fecha:
                entry_fecha.insert(0, fecha.strftime("%d/%m/%Y"))

    def guardar():
        nombre = entry_nombre.get().strip()
        apellido = entry_apellido.get().strip()
        genero = combo_genero.get().strip()
        fecha_texto = entry_fecha.get().strip()

        if not nombre or not apellido or not genero or not fecha_texto:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        try:
            fecha_dt = datetime.strptime(fecha_texto, "%d/%m/%Y")
        except ValueError:
            messagebox.showerror("Error", "La fecha debe tener formato dd/mm/yyyy")
            return

        if paciente_id:
            pacientes_ctrl.editar_paciente(paciente_id, nombre, apellido, genero, fecha_dt)
            messagebox.showinfo("Correcto", "Paciente actualizado correctamente")
        else:
            pacientes_ctrl.crear_paciente(nombre, apellido, genero, fecha_dt)
            messagebox.showinfo("Correcto", "Paciente guardado correctamente")

        if callback_recargar:
            callback_recargar()
        ventana.destroy()

    ttk.Button(ventana, text="Guardar", command=guardar).pack(pady=20)


def abrir_formulario_tension(
    tensiones_ctrl,
    paciente_id,
    callback_recargar=None,
    tension_id=None
):
    ventana = tk.Toplevel()
    ventana.title("Editar tensión" if tension_id else "Nueva tensión")
    ventana.geometry("450x700")
    ventana.configure(bg="#f5f6fa")

    ttk.Label(ventana, text="Sistólica").pack(pady=5)
    entry_sistolica = ttk.Entry(ventana, width=30)
    entry_sistolica.pack()

    ttk.Label(ventana, text="Diastólica").pack(pady=5)
    entry_diastolica = ttk.Entry(ventana, width=30)
    entry_diastolica.pack()

    ttk.Label(ventana, text="Método").pack(pady=5)
    entry_metodo = ttk.Entry(ventana, width=30)
    entry_metodo.pack()

    ttk.Label(ventana, text="Sitio").pack(pady=5)
    entry_sitio = ttk.Entry(ventana, width=30)
    entry_sitio.pack()

    ttk.Label(ventana, text="Brazalete").pack(pady=5)
    entry_brazalete = ttk.Entry(ventana, width=30)
    entry_brazalete.pack()

    ttk.Label(ventana, text="Dispositivo").pack(pady=5)
    entry_dispositivo = ttk.Entry(ventana, width=30)
    entry_dispositivo.pack()

    ttk.Label(ventana, text="Estado").pack(pady=5)
    combo_estado = ttk.Combobox(
        ventana,
        values=["registered", "preliminary", "final", "amended", "corrected", "cancelled"],
        state="readonly",
        width=27
    )
    combo_estado.pack()
    combo_estado.set("final")

    ttk.Label(ventana, text="Fecha (dd/mm/yyyy hh:mm)").pack(pady=5)
    entry_fecha = ttk.Entry(ventana, width=30)
    entry_fecha.pack()

    ttk.Label(ventana, text="Valoración").pack(pady=5)
    entry_valoracion = ttk.Entry(ventana, width=30)
    entry_valoracion.pack()

    if tension_id:
        tension = next(
            (t for t in tensiones_ctrl.listar_tensiones_por_paciente(paciente_id)
             if str(t["_id"]) == str(tension_id)),
            None
        )
        if tension:
            valores = tension.get("valores", {})
            entry_sistolica.insert(0, valores.get("sistolica", ""))
            entry_diastolica.insert(0, valores.get("diastolica", ""))
            entry_metodo.insert(0, valores.get("metodo", ""))
            entry_sitio.insert(0, valores.get("sitio", ""))
            entry_brazalete.insert(0, valores.get("brazalete", ""))
            entry_dispositivo.insert(0, valores.get("dispositivo", ""))
            combo_estado.set(tension.get("estado", "final"))
            fecha = tension.get("fecha")
            if fecha:
                entry_fecha.insert(0, fecha.strftime("%d/%m/%Y %H:%M"))
            entry_valoracion.insert(0, tension.get("valoracion", ""))

    def guardar():
        try:
            sistolica = int(entry_sistolica.get().strip())
            diastolica = int(entry_diastolica.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Sistólica y diastólica deben ser números enteros")
            return

        metodo = entry_metodo.get().strip()
        sitio = entry_sitio.get().strip()
        brazalete = entry_brazalete.get().strip()
        dispositivo = entry_dispositivo.get().strip()
        estado = combo_estado.get().strip()
        fecha_texto = entry_fecha.get().strip()
        valoracion = entry_valoracion.get().strip()

        if not all([metodo, sitio, brazalete, dispositivo, estado, fecha_texto, valoracion]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        if sistolica <= 0 or diastolica <= 0:
            messagebox.showerror("Error", "Los valores deben ser positivos")
            return

        if diastolica > sistolica:
            messagebox.showerror("Error", "La diastólica no puede ser mayor que la sistólica")
            return

        try:
            fecha_dt = datetime.strptime(fecha_texto, "%d/%m/%Y %H:%M")
        except ValueError:
            messagebox.showerror("Error", "La fecha debe tener formato dd/mm/yyyy hh:mm")
            return

        if tension_id:
            tensiones_ctrl.editar_tension(
                tension_id, paciente_id, sistolica, diastolica,
                metodo, sitio, brazalete, dispositivo, estado, fecha_dt, valoracion
            )
            messagebox.showinfo("Correcto", "Tensión actualizada correctamente")
        else:
            tensiones_ctrl.crear_tension(
                paciente_id, sistolica, diastolica,
                metodo, sitio, brazalete, dispositivo, estado, fecha_dt, valoracion
            )
            messagebox.showinfo("Correcto", "Tensión guardada correctamente")

        if callback_recargar:
            callback_recargar()
        ventana.destroy()

    ttk.Button(ventana, text="Guardar", command=guardar).pack(pady=20)