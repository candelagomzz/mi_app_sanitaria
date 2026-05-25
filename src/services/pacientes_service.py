import uuid
from datetime import datetime

from src.repositories.pacientes_repo import (
    obtener_pacientes,
    obtener_paciente_por_id,
    crear_paciente,
    actualizar_paciente,
    eliminar_paciente
)


def listar():
    return obtener_pacientes()


def obtener(paciente_id):
    return obtener_paciente_por_id(paciente_id)


def alta(nombre, apellido, genero, fecha_nacimiento):
    datos = {
        "_id": str(uuid.uuid4()),
        "nombre": nombre,
        "apellido": apellido,
        "género": genero,
        "fechaNacimiento": fecha_nacimiento
    }
    return crear_paciente(datos)


def modificar(paciente_id, nombre, apellido, genero, fecha_nacimiento):
    datos = {
        "nombre": nombre,
        "apellido": apellido,
        "género": genero,
        "fechaNacimiento": fecha_nacimiento
    }
    return actualizar_paciente(paciente_id, datos)


def baja(paciente_id):
    return eliminar_paciente(paciente_id)