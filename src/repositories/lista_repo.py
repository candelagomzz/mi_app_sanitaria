from src.configuracion.db import get_db

db = get_db()
collection = db["lista"]


def obtener_lista():
    return list(collection.find())


def obtener_lista_por_servicio(servicio):
    return list(collection.find({"servicio": servicio}))


def obtener_pendientes_por_servicio(servicio):
    return list(collection.find({
        "servicio": servicio,
        "estado": "pendiente"
    }))


def crear_solicitud(datos):
    return collection.insert_one(datos)


def actualizar_estado(solicitud_id, nuevo_estado):
    return collection.update_one(
        {"_id": solicitud_id},
        {"$set": {"estado": nuevo_estado}}
    )


def eliminar_solicitud(solicitud_id):
    return collection.delete_one({"_id": solicitud_id})


def obtener_solicitud_por_id(solicitud_id):
    return collection.find_one({"_id": solicitud_id})