from src.repositories.tensiones_repo import (
    obtener_tensiones_por_paciente,
    crear_tension,
    eliminar_tension
)


def listar_tensiones(paciente_id):
    return obtener_tensiones_por_paciente(paciente_id)


def guardar_tension(datos):
    return crear_tension(datos)


def borrar_tension(tension_id):
    return eliminar_tension(tension_id)