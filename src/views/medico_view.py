import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta


def abrir_medico_view(lista_ctrl, pacientes_ctrl, tensiones_ctrl):
    ventana = tk.Toplevel()
    ventana.title("Consulta médica")
    ventana.geometry("1150x620")
    ventana.configure(bg="#f5f6fa")

    ttk.Label(
        ventana, text="👨‍⚕️ Consulta médica", style="Titulo.TLabel"
    ).pack(pady=10)

    pacientes = pacientes_ctrl.listar_pacientes()

    frame_principal = ttk.Frame(ventana)
    frame_principal.pack(fill="x", padx=10, pady=5)

    # ---- CONSULTAS PENDIENTES ----
    frame_consultas = ttk.Frame(frame_principal)
    frame_consultas.pack(side="left", fill="both", expand=True, padx=5)

    ttk.Label(frame_consultas, text="Consultas pendientes",
              font=("Segoe UI", 11, "bold")).pack(pady=5)

    tabla_consultas = ttk.Treeview(
        frame_consultas,
        columns=("paciente", "fecha", "estado"),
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

    # ---- HISTÓRICO TENSIONES ----
    frame_historico = ttk.Frame(frame_principal)
    frame_historico.pack(side="right", fill="both", expand=True, padx=5)

    ttk.Label(frame_historico, text="Histórico de tensiones",
              font=("Segoe UI", 11, "bold")).pack(pady=5)

    tabla_tensiones = ttk.Treeview(
        frame_historico,
        columns=("fecha", "sistolica", "diastolica", "valoracion"),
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

    # ---- SOLICITUD DE TOMAS ----
    frame_recurrente = ttk.Frame(ventana)
    frame_recurrente.pack(pady=15)

    ttk.Label(frame_recurrente, text="Solicitud de tomas de tensión",
              font=("Segoe UI", 11, "bold")).grid(row=0, column=0, columnspan=4, pady=(0, 8))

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

    # ---- FUNCIONES ----

    def nombre_paciente(paciente_id):
        p = next((p for p in pacientes if str(p["_id"]) == str(paciente_id)), None)
        return f"{p['nombre']} {p['apellido']}" if p else "—"

    def cargar_consultas():
        for item in tabla_consultas.get_children():
            tabla_consultas.delete(item)
        consultas = sorted(
            lista_ctrl.listar_pendientes("consulta"),
            key=lambda c: c.get("fecha_hora")
        )
        for c in consultas:
            fecha = c["fecha_hora"].strftime("%d/%m/%Y %H:%M")
            tabla_consultas.insert("", "end", iid=c["_id"], values=(
                nombre_paciente(c["paciente_id"]),
                fecha,
                c["estado"]
            ))

    def cargar_historico(event=None):
        for item in tabla_tensiones.get_children():
            tabla_tensiones.delete(item)

        selected = tabla_consultas.selection()
        if not selected:
            return

        consultas = lista_ctrl.listar_pendientes("consulta")
        solicitud = next(
            (c for c in consultas if str(c["_id"]) == str(selected[0])), None
        )
        if not solicitud:
            return

        tensiones = sorted(
            tensiones_ctrl.listar_tensiones_por_paciente(solicitud["paciente_id"]),
            key=lambda t: t.get("fecha")
        )
        for t in tensiones:
            fecha = t.get("fecha", "")
            if fecha:
                fecha = fecha.strftime("%d/%m/%Y %H:%M")
            valores = t.get("valores", {})
            tabla_tensiones.insert("", "end", values=(
                fecha,
                valores.get("sistolica", ""),
                valores.get("diastolica", ""),
                t.get("valoracion", "")
            ))

    def solicitar_toma():
        selected = tabla_consultas.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una consulta")
            return

        consultas = lista_ctrl.listar_pendientes("consulta")
        solicitud = next(
            (c for c in consultas if str(c["_id"]) == str(selected[0])), None
        )
        if not solicitud:
            return

        tipo = combo_tipo.get()
        try:
            repeticiones = int(entry_repeticiones.get().strip())
            if repeticiones <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Las repeticiones deben ser un número positivo")
            return

        fecha_base = datetime.now()
        for i in range(repeticiones):
            if tipo == "diaria":
                fecha = fecha_base + timedelta(days=i)
            elif tipo == "semanal":
                fecha = fecha_base + timedelta(weeks=i)
            else:
                fecha = fecha_base

            lista_ctrl.crear_solicitud(solicitud["paciente_id"], fecha, "enfermeria")

        messagebox.showinfo(
            "Correcto",
            f"Se han creado {repeticiones} solicitud/es de enfermería"
        )

    def marcar_consulta_atendida():
        selected = tabla_consultas.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una consulta")
            return
        lista_ctrl.cambiar_estado(selected[0], "atendido")
        cargar_consultas()
        for item in tabla_tensiones.get_children():
            tabla_tensiones.delete(item)
        messagebox.showinfo("Correcto", "Consulta marcada como atendida")

    # ---- BOTONES ----
    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=10)

    ttk.Button(
        frame_botones, text="🩺 Solicitar toma tensión",
        command=solicitar_toma, width=30
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones, text="✅ Marcar consulta atendida",
        command=marcar_consulta_atendida, width=30
    ).pack(side="left", padx=5)

    tabla_consultas.bind("<<TreeviewSelect>>", cargar_historico)
    cargar_consultas()