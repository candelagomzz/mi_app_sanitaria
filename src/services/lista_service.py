import uuid

from src.repositories.lista_repo import (
    obtener_lista,
    obtener_pendientes_por_servicio,
    obtener_solicitud_por_id,
    crear_solicitud,
    actualizar_estado,
    eliminar_solicitud
)


def listar():
    return obtener_lista()


def listar_pendientes(servicio):
    return obtener_pendientes_por_servicio(servicio)


def obtener(solicitud_id):
    return obtener_solicitud_por_id(solicitud_id)


def alta(paciente_id, fecha_hora, servicio):
    datos = {
        "_id": str(uuid.uuid4()),
        "paciente_id": paciente_id,
        "fecha_hora": fecha_hora,
        "servicio": servicio,
        "estado": "pendiente"
    }
    return crear_solicitud(datos)


def cambiar_estado(solicitud_id, estado):
    return actualizar_estado(solicitud_id, estado)


def baja(solicitud_id):
    return eliminar_solicitud(solicitud_id)