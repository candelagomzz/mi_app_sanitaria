import tkinter as tk
from tkinter import ttk, messagebox

from src.views.formularios import abrir_formulario_paciente
from src.views.tensiones_view import abrir_tensiones


def abrir_ventana_pacientes(pacientes_ctrl, tensiones_ctrl):
    ventana = tk.Toplevel()
    ventana.title("Pacientes")
    ventana.geometry("1000x500")
    ventana.configure(bg="#f5f6fa")

    titulo = ttk.Label(ventana, text="Listado de pacientes", style="Titulo.TLabel")
    titulo.pack(pady=10)

    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=15)

    btn_nuevo = ttk.Button(frame_botones, text="Nuevo paciente", width=25)
    btn_nuevo.pack(side="left", padx=5)

    btn_editar = ttk.Button(frame_botones, text="Editar paciente", width=25)
    btn_editar.pack(side="left", padx=5)

    btn_eliminar = ttk.Button(frame_botones, text="Eliminar paciente", width=25)
    btn_eliminar.pack(side="left", padx=5)

    frame_busqueda = ttk.Frame(ventana)
    frame_busqueda.pack(pady=10)

    ttk.Label(frame_busqueda, text="Buscar paciente:").pack(side="left", padx=5)

    entry_buscar = ttk.Entry(frame_busqueda, width=40)
    entry_buscar.pack(side="left", padx=5)

    contador_label = ttk.Label(ventana, text="Pacientes registrados: 0")
    contador_label.pack(pady=5)

    columnas = ("nombre", "apellido", "genero", "fechaNacimiento")
    tabla = ttk.Treeview(ventana, columns=columnas, show="headings")
    tabla.pack(fill="both", expand=True, padx=10, pady=10)

    tabla.heading("nombre", text="Nombre")
    tabla.heading("apellido", text="Apellido")
    tabla.heading("genero", text="Género")
    tabla.heading("fechaNacimiento", text="Fecha Nacimiento")

    tabla.column("nombre", width=180)
    tabla.column("apellido", width=180)
    tabla.column("genero", width=120)
    tabla.column("fechaNacimiento", width=150)

    def cargar_pacientes(filtro=""):
        for item in tabla.get_children():
            tabla.delete(item)

        pacientes = pacientes_ctrl.listar_pacientes()
        pacientes = sorted(pacientes, key=lambda p: p.get("apellido", "").lower())
        filtro = filtro.lower().strip()
        total = 0

        for p in pacientes:
            nombre = p.get("nombre", "")
            apellido = p.get("apellido", "")
            genero = p.get("género", "")
            fecha = p.get("fechaNacimiento", "")

            if filtro and filtro not in f"{nombre} {apellido} {genero}".lower():
                continue

            if fecha:
                fecha = fecha.strftime("%d/%m/%Y")

            total += 1
            tabla.insert("", "end", iid=p.get("_id", ""),
                         values=(nombre, apellido, genero, fecha))

        contador_label.config(text=f"Pacientes registrados: {total}")

    def borrar_paciente():
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona un paciente")
            return

        item = tabla.item(selected[0])
        nombre, apellido = item["values"][0], item["values"][1]

        if messagebox.askyesno("Confirmar", f"¿Eliminar paciente {nombre} {apellido}?"):
            pacientes_ctrl.eliminar_paciente(selected[0])
            messagebox.showinfo("Correcto", "Paciente eliminado correctamente")
            cargar_pacientes(entry_buscar.get())

    def editar_paciente():
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona un paciente")
            return
        abrir_formulario_paciente(pacientes_ctrl, cargar_pacientes, selected[0])

    def on_select(event):
        selected = tabla.selection()
        if selected:
            item = tabla.item(selected[0])
            nombre_completo = f"{item['values'][0]} {item['values'][1]}"
            abrir_tensiones(tensiones_ctrl, selected[0], nombre_completo)

    entry_buscar.bind("<KeyRelease>", lambda e: cargar_pacientes(entry_buscar.get()))
    tabla.bind("<<TreeviewSelect>>", on_select)

    btn_nuevo.config(command=lambda: abrir_formulario_paciente(pacientes_ctrl, cargar_pacientes))
    btn_editar.config(command=editar_paciente)
    btn_eliminar.config(command=borrar_paciente)

    cargar_pacientes()