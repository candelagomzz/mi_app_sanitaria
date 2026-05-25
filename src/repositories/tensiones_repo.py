from src.configuracion.db import get_db
from src.configuracion.config import TENSIONES_COLLECTION


def _collection():
    return get_db()[TENSIONES_COLLECTION]


def obtener_tensiones():
    return list(_collection().find())


def obtener_tensiones_por_paciente(paciente_id):
    return list(_collection().find({"id_paciente": paciente_id}))


def crear_tension(data):
    return _collection().insert_one(data)


def actualizar_tension(tension_id, datos):
    return _collection().update_one(
        {"_id": tension_id},
        {"$set": datos}
    )


def eliminar_tension(tension_id):
    return _collection().delete_one({"_id": tension_id})