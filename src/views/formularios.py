import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import uuid

from src.repositories.pacientes_repo import (
    crear_paciente,
    obtener_pacientes,
    actualizar_paciente
)

from src.repositories.tensiones_repo import (
    crear_tension,
    actualizar_tension,
    obtener_tensiones_por_paciente
)


def abrir_formulario_paciente(callback_recargar=None, paciente_id=None):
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
        values=["Masculino", "Femenino", "Otro"],
        state="readonly",
        width=27
    )
    combo_genero.pack()

    combo_genero.set("Masculino")

    ttk.Label(
        ventana,
        text="Fecha nacimiento (dd/mm/yyyy)"
    ).pack(pady=5)

    entry_fecha = ttk.Entry(ventana, width=30)
    entry_fecha.pack()

    if paciente_id:
        pacientes = obtener_pacientes()

        paciente = next(
            (p for p in pacientes if str(p["_id"]) == str(paciente_id)),
            None
        )

        if paciente:
            entry_nombre.insert(0, paciente.get("nombre", ""))
            entry_apellido.insert(0, paciente.get("apellido", ""))

            combo_genero.set(
                paciente.get("género", "Otro")
            )

            fecha = paciente.get("fechaNacimiento")

            if fecha:
                entry_fecha.insert(
                    0,
                    fecha.strftime("%d/%m/%Y")
                )

    def guardar():
        nombre = entry_nombre.get().strip()
        apellido = entry_apellido.get().strip()
        genero = combo_genero.get().strip()
        fecha_texto = entry_fecha.get().strip()

        if not nombre or not apellido or not genero or not fecha_texto:
            messagebox.showerror(
                "Error",
                "Todos los campos son obligatorios"
            )
            return

        try:
            fecha_dt = datetime.strptime(
                fecha_texto,
                "%d/%m/%Y"
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "La fecha debe tener formato dd/mm/yyyy"
            )
            return

        datos_paciente = {
            "nombre": nombre,
            "apellido": apellido,
            "género": genero,
            "fechaNacimiento": fecha_dt
        }

        if paciente_id:

            actualizar_paciente(
                paciente_id,
                datos_paciente
            )

            messagebox.showinfo(
                "Correcto",
                "Paciente actualizado correctamente"
            )

        else:
            datos_paciente["_id"] = str(uuid.uuid4())

            crear_paciente(datos_paciente)

            messagebox.showinfo(
                "Correcto",
                "Paciente guardado correctamente"
            )

        if callback_recargar:
            callback_recargar()

        ventana.destroy()

    ttk.Button(
        ventana,
        text="Guardar",
        command=guardar
    ).pack(pady=20)


def abrir_formulario_tension(
    paciente_id,
    callback_recargar=None,
    tension_id=None
):
    ventana = tk.Toplevel()

    ventana.title(
        "Editar tensión" if tension_id else "Nueva tensión"
    )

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

    entry_estado = ttk.Entry(ventana, width=30)
    entry_estado.pack()

    ttk.Label(
        ventana,
        text="Fecha (dd/mm/yyyy hh:mm)"
    ).pack(pady=5)

    entry_fecha = ttk.Entry(ventana, width=30)
    entry_fecha.pack()

    ttk.Label(ventana, text="Valoración").pack(pady=5)

    entry_valoracion = ttk.Entry(ventana, width=30)
    entry_valoracion.pack()

    ttk.Label(
        ventana,
        text="¿Valor en rango? (true/false)"
    ).pack(pady=5)

    entry_rango = ttk.Entry(ventana, width=30)
    entry_rango.pack()

    # -----------------------------------
    # CARGAR DATOS SI ES EDICIÓN
    # -----------------------------------

    if tension_id:

        tensiones = obtener_tensiones_por_paciente(
            paciente_id
        )

        tension = next(
            (t for t in tensiones if str(t["_id"]) == str(tension_id)),
            None
        )

        if tension:

            valores = tension.get("valores", {})

            entry_sistolica.insert(
                0,
                valores.get("sistolica", "")
            )

            entry_diastolica.insert(
                0,
                valores.get("diastolica", "")
            )

            entry_metodo.insert(
                0,
                valores.get("metodo", "")
            )

            entry_sitio.insert(
                0,
                valores.get("sitio", "")
            )

            entry_brazalete.insert(
                0,
                valores.get("brazalete", "")
            )

            entry_dispositivo.insert(
                0,
                valores.get("dispositivo", "")
            )

            entry_estado.insert(
                0,
                tension.get("estado", "")
            )

            fecha = tension.get("fecha")

            if fecha:
                entry_fecha.insert(
                    0,
                    fecha.strftime("%d/%m/%Y %H:%M")
                )

            entry_valoracion.insert(
                0,
                tension.get("valoracion", "")
            )

            entry_rango.insert(
                0,
                str(
                    tension.get(
                        "valor_en_rango",
                        False
                    )
                ).lower()
            )

    # -----------------------------------
    # GUARDAR
    # -----------------------------------

    def guardar():
        try:
            sistolica = int(
                entry_sistolica.get().strip()
            )

            diastolica = int(
                entry_diastolica.get().strip()
            )

            metodo = entry_metodo.get().strip()

            sitio = entry_sitio.get().strip()

            brazalete = entry_brazalete.get().strip()

            dispositivo = entry_dispositivo.get().strip()

            estado = entry_estado.get().strip()

            fecha_texto = entry_fecha.get().strip()

            valoracion = entry_valoracion.get().strip()

            valor_rango_texto = (
                entry_rango.get().strip().lower()
            )

            if not all([
                metodo,
                sitio,
                brazalete,
                dispositivo,
                estado,
                fecha_texto,
                valoracion,
                valor_rango_texto
            ]):

                messagebox.showerror(
                    "Error",
                    "Todos los campos son obligatorios"
                )
                return

            if sistolica <= 0 or diastolica <= 0:

                messagebox.showerror(
                    "Error",
                    "Los valores deben ser positivos"
                )
                return

            if diastolica > sistolica:

                messagebox.showerror(
                    "Error",
                    "La diastólica no puede ser mayor"
                )
                return

            fecha_dt = datetime.strptime(
                fecha_texto,
                "%d/%m/%Y %H:%M"
            )

            if valor_rango_texto == "true":
                valor_en_rango = True

            elif valor_rango_texto == "false":
                valor_en_rango = False

            else:
                messagebox.showerror(
                    "Error",
                    "Valor en rango debe ser true o false"
                )
                return

            nueva_tension = {
                "_id": tension_id if tension_id else str(uuid.uuid4()),

                "id_paciente": paciente_id,

                "valores": {
                    "sistolica": sistolica,
                    "diastolica": diastolica,
                    "metodo": metodo,
                    "sitio": sitio,
                    "brazalete": brazalete,
                    "dispositivo": dispositivo
                },

                "estado": estado,

                "fecha": fecha_dt,

                "valoracion": valoracion,

                "valor_en_rango": valor_en_rango
            }

            if tension_id:

                actualizar_tension(
                    tension_id,
                    nueva_tension
                )

                messagebox.showinfo(
                    "Correcto",
                    "Tensión actualizada correctamente"
                )

            else:

                crear_tension(nueva_tension)

                messagebox.showinfo(
                    "Correcto",
                    "Tensión guardada correctamente"
                )

            if callback_recargar:
                callback_recargar()

            ventana.destroy()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Revisa números y formato de fecha"
            )

    ttk.Button(
        ventana,
        text="Guardar",
        command=guardar
    ).pack(pady=20)