import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from src.views.formularios import abrir_formulario_tension


def abrir_tensiones(tensiones_ctrl, paciente_id, nombre_paciente):
    ventana = tk.Toplevel()
    ventana.title("Tensiones")
    ventana.geometry("1050x600")
    ventana.configure(bg="#f5f6fa")

    ttk.Label(
        ventana,
        text=f"Tensiones de {nombre_paciente}",
        style="Titulo.TLabel"
    ).pack(pady=10)

    lbl_estudio = ttk.Label(
        ventana,
        text="Media: - | Última toma: -",
        font=("Segoe UI", 11, "bold")
    )
    lbl_estudio.pack(pady=5)

    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=10)

    columnas = ("fecha", "sistolica", "diastolica", "estado", "valoracion")
    tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=12)
    tabla.pack(fill="both", expand=True, padx=10, pady=10)

    tabla.heading("fecha", text="Fecha")
    tabla.heading("sistolica", text="Sistólica")
    tabla.heading("diastolica", text="Diastólica")
    tabla.heading("estado", text="Estado")
    tabla.heading("valoracion", text="Valoración")

    tabla.column("fecha", width=160)
    tabla.column("sistolica", width=120)
    tabla.column("diastolica", width=120)
    tabla.column("estado", width=120)
    tabla.column("valoracion", width=300)

    tabla.tag_configure("normal", background="#d4edda")
    tabla.tag_configure("elevada", background="#fff3cd")
    tabla.tag_configure("hipertension", background="#f8d7da")

    def cargar_tensiones():
        for item in tabla.get_children():
            tabla.delete(item)

        tensiones = sorted(
            tensiones_ctrl.listar_tensiones_por_paciente(paciente_id),
            key=lambda t: t.get("fecha")
        )

        # Estudio: media y última toma usando el controller
        media_s, media_d = tensiones_ctrl.media_tensiones(paciente_id)
        ultima = tensiones_ctrl.ultima_toma(paciente_id)

        if media_s is not None:
            v_ultima = ultima.get("valores", {})
            lbl_estudio.config(
                text=(
                    f"Media: {media_s}/{media_d} mmHg | "
                    f"Última toma: {v_ultima.get('sistolica')}/"
                    f"{v_ultima.get('diastolica')} mmHg"
                )
            )
        else:
            lbl_estudio.config(text="Media: - | Última toma: -")

        for t in tensiones:
            fecha = t.get("fecha", "")
            if fecha:
                fecha = fecha.strftime("%d/%m/%Y %H:%M")

            valores = t.get("valores", {})
            valoracion = t.get("valoracion", "")
            valoracion_lower = valoracion.lower()

            if "normal" in valoracion_lower:
                tag = "normal"
            elif ("elevada" in valoracion_lower
                  or "hipotensión" in valoracion_lower
                  or "hipotension" in valoracion_lower):
                tag = "elevada"
            elif ("hipertensión" in valoracion_lower
                  or "hipertension" in valoracion_lower
                  or "crisis" in valoracion_lower):
                tag = "hipertension"
            else:
                tag = "normal" if t.get("valor_en_rango") else "hipertension"

            tabla.insert(
                "", "end",
                iid=t.get("_id", ""),
                values=(
                    fecha,
                    valores.get("sistolica", ""),
                    valores.get("diastolica", ""),
                    t.get("estado", ""),
                    valoracion
                ),
                tags=(tag,)
            )

    def borrar_tension():
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una tensión")
            return
        if messagebox.askyesno("Confirmar", "¿Eliminar esta tensión?"):
            tensiones_ctrl.eliminar_tension(selected[0])
            messagebox.showinfo("Correcto", "Tensión eliminada correctamente")
            cargar_tensiones()

    def editar_tension():
        selected = tabla.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecciona una tensión")
            return
        abrir_formulario_tension(tensiones_ctrl, paciente_id, cargar_tensiones, selected[0])

    def exportar_informe():
        tensiones = tensiones_ctrl.listar_tensiones_por_paciente(paciente_id)
        ruta = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Archivo de texto", "*.txt")],
            title="Guardar informe"
        )
        if not ruta:
            return

        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write("INFORME CLÍNICO DEL PACIENTE\n")
            archivo.write("=" * 40 + "\n\n")
            archivo.write(f"Paciente: {nombre_paciente}\n")
            archivo.write(f"Total tensiones: {len(tensiones)}\n\n")

            for t in tensiones:
                fecha = t.get("fecha", "")
                if fecha:
                    fecha = fecha.strftime("%d/%m/%Y %H:%M")
                valores = t.get("valores", {})
                archivo.write(f"Fecha: {fecha}\n")
                archivo.write(f"Sistólica: {valores.get('sistolica', '')}\n")
                archivo.write(f"Diastólica: {valores.get('diastolica', '')}\n")
                archivo.write(f"Estado: {t.get('estado', '')}\n")
                archivo.write(f"Valoración: {t.get('valoracion', '')}\n")
                archivo.write("-" * 40 + "\n")

        messagebox.showinfo("Correcto", "Informe exportado correctamente")

    ttk.Button(
        frame_botones, text="Nueva tensión", width=20,
        command=lambda: abrir_formulario_tension(tensiones_ctrl, paciente_id, cargar_tensiones)
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones, text="Editar tensión", width=20,
        command=editar_tension
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones, text="Eliminar tensión", width=20,
        command=borrar_tension
    ).pack(side="left", padx=5)

    ttk.Button(
        frame_botones, text="Exportar informe", width=20,
        command=exportar_informe
    ).pack(side="left", padx=5)

    cargar_tensiones()