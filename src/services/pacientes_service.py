from src.repositories.pacientes_repo import (
    obtener_pacientes,
    crear_paciente,
    eliminar_paciente,
    actualizar_paciente
)


def listar_pacientes():
    return obtener_pacientes()


def guardar_paciente(datos):
    return crear_paciente(datos)


def borrar_paciente(paciente_id):
    return eliminar_paciente(paciente_id)


def editar_paciente(paciente_id, datos):
    return actualizar_paciente(paciente_id, datos)