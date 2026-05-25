from src.configuracion.db import get_db
from src.configuracion.config import LISTA_COLLECTION


def _collection():
    return get_db()[LISTA_COLLECTION]


def obtener_lista():
    return list(_collection().find())


def obtener_pendientes_por_servicio(servicio):
    return list(_collection().find({
        "servicio": servicio,
        "estado": "pendiente"
    }))


def obtener_solicitud_por_id(solicitud_id):
    return _collection().find_one({"_id": solicitud_id})


def crear_solicitud(datos):
    return _collection().insert_one(datos)


def actualizar_estado(solicitud_id, nuevo_estado):
    return _collection().update_one(
        {"_id": solicitud_id},
        {"$set": {"estado": nuevo_estado}}
    )


def eliminar_solicitud(solicitud_id):
    return _collection().delete_one({"_id": solicitud_id})