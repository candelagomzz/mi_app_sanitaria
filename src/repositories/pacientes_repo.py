from src.configuracion.db import get_db
from src.configuracion.config import PACIENTES_COLLECTION


def _collection():
    return get_db()[PACIENTES_COLLECTION]


def obtener_pacientes():
    return list(_collection().find())


def obtener_paciente_por_id(paciente_id):
    return _collection().find_one({"_id": paciente_id})


def crear_paciente(data):
    return _collection().insert_one(data)


def actualizar_paciente(paciente_id, datos):
    return _collection().update_one(
        {"_id": paciente_id},
        {"$set": datos}
    )


def eliminar_paciente(paciente_id):
    return _collection().delete_one({"_id": paciente_id})