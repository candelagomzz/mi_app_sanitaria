import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from src.repositories.tensiones_repo import (
    obtener_tensiones_por_paciente,
    eliminar_tension
)

from src.views.formularios import abrir_formulario_tension


def abrir_tensiones(paciente_id, nombre_paciente):
    ventana = tk.Toplevel()
    ventana.title("Tensiones")
    ventana.geometry("1050x600")
    ventana.configure(bg="#f5f6fa")

    titulo = ttk.Label(
        ventana,
        text=f"Tensiones de {nombre_paciente}",
        style="Titulo.TLabel"
    )
    titulo.pack(pady=10)

    lbl_estudio = ttk.Label(
        ventana,
        text="Media: - | Última toma: -",
        font=("Segoe UI", 11, "bold")
    )
    lbl_estudio.pack(pady=5)

    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(pady=10)

    columnas = (
        "fecha",
        "sistolica",
        "diastolica",
        "estado",
        "valoracion"
    )

    tabla = ttk.Treeview(
        ventana,
        columns=columnas,
        show="headings",
        height=12
    )

    tabla.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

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

        tensiones = obtener_tensiones_por_paciente(paciente_id)

        tensiones = sorted(
            tensiones,
            key=lambda t: t.get("fecha")
        )

        if tensiones:
            sistolicas = []
            diastolicas = []

            for t in tensiones:
                valores = t.get("valores", {})

                sistolica = valores.get("sistolica")
                diastolica = valores.get("diastolica")

                if sistolica is not None:
                    sistolicas.append(sistolica)

                if diastolica is not None:
                    diastolicas.append(diastolica)

            media_sistolica = round(
                sum(sistolicas) / len(sistolicas),
                1
            )

            media_diastolica = round(
                sum(diastolicas) / len(diastolicas),
                1
            )

            ultima = tensiones[-1]
            valores_ultima = ultima.get("valores", {})

            lbl_estudio.config(
                text=(
                    f"Media: {media_sistolica}/{media_diastolica} mmHg | "
                    f"Última toma: "
                    f"{valores_ultima.get('sistolica')}/"
                    f"{valores_ultima.get('diastolica')} mmHg"
                )
            )

        else:
            lbl_estudio.config(
                text="Media: - | Última toma: -"
            )

        for t in tensiones:
            fecha = t.get("fecha", "")

            if fecha:
                fecha = fecha.strftime("%d/%m/%Y %H:%M")

            valores = t.get("valores", {})

            valoracion = t.get("valoracion", "")
            valoracion_lower = valoracion.lower()

            tag = ""

            if "normal" in valoracion_lower:
                tag = "normal"

            elif (
                "elevada" in valoracion_lower
                or "hipotensión" in valoracion_lower
                or "hipotension" in valoracion_lower
            ):
                tag = "elevada"

            elif (
                "hipertensión" in valoracion_lower
                or "hipertension" in valoracion_lower
                or "crisis" in valoracion_lower
            ):
                tag = "hipertension"

            tabla.insert(
                "",
                "end",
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
            messagebox.showwarning(
                "Aviso",
                "Selecciona una tensión"
            )
            return

        tension_id = selected[0]

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Eliminar esta tensión?"
        )

        if confirmar:
            eliminar_tension(tension_id)

            messagebox.showinfo(
                "Correcto",
                "Tensión eliminada correctamente"
            )

            cargar_tensiones()

    def editar_tension():
        selected = tabla.selection()

        if not selected:
            messagebox.showwarning(
                "Aviso",
                "Selecciona una tensión"
            )
            return

        tension_id = selected[0]

        abrir_formulario_tension(
            paciente_id,
            cargar_tensiones,
            tension_id
        )

    def exportar_informe():
        tensiones = obtener_tensiones_por_paciente(
            paciente_id
        )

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
                archivo.write(
                    f"Sistólica: {valores.get('sistolica', '')}\n"
                )
                archivo.write(
                    f"Diastólica: {valores.get('diastolica', '')}\n"
                )
                archivo.write(f"Estado: {t.get('estado', '')}\n")
                archivo.write(
                    f"Valoración: {t.get('valoracion', '')}\n"
                )
                archivo.write("-" * 40 + "\n")

        messagebox.showinfo(
            "Correcto",
            "Informe exportado correctamente"
        )

    btn_nueva = ttk.Button(
        frame_botones,
        text="Nueva tensión",
        width=20,
        command=lambda: abrir_formulario_tension(
            paciente_id,
            cargar_tensiones
        )
    )
    btn_nueva.pack(side="left", padx=5)

    btn_editar = ttk.Button(
        frame_botones,
        text="Editar tensión",
        width=20,
        command=editar_tension
    )
    btn_editar.pack(side="left", padx=5)

    btn_eliminar = ttk.Button(
        frame_botones,
        text="Eliminar tensión",
        width=20,
        command=borrar_tension
    )
    btn_eliminar.pack(side="left", padx=5)

    btn_exportar = ttk.Button(
        frame_botones,
        text="Exportar informe",
        width=20,
        command=exportar_informe
    )
    btn_exportar.pack(side="left", padx=5)

    cargar_tensiones()