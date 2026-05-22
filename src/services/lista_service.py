from src.repositories.lista_repo import (
    obtener_lista,
    obtener_lista_por_servicio,
    obtener_pendientes_por_servicio,
    crear_solicitud,
    actualizar_estado,
    eliminar_solicitud,
    obtener_solicitud_por_id
)


def listar_todo():
    return obtener_lista()


def listar_por_servicio(servicio):
    return obtener_lista_por_servicio(servicio)


def listar_pendientes(servicio):
    return obtener_pendientes_por_servicio(servicio)


def alta_solicitud(datos):
    return crear_solicitud(datos)


def cambiar_estado(solicitud_id, estado):
    return actualizar_estado(solicitud_id, estado)


def borrar_solicitud(solicitud_id):
    return eliminar_solicitud(solicitud_id)


def buscar_solicitud(solicitud_id):
    return obtener_solicitud_por_id(solicitud_id)