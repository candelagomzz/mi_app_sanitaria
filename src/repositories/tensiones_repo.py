from src.configuracion.db import get_db

db = get_db()
collection = db["tensiones"]

def obtener_tensiones():
    return list(collection.find())

def obtener_tensiones_por_paciente(paciente_id):
    return list(collection.find({"id_paciente": paciente_id}))

def crear_tension(data):
    return collection.insert_one(data)

def eliminar_tension(tension_id):
    return collection.delete_one({"_id": tension_id})

def actualizar_tension(tension_id, datos):
    return collection.update_one(
        {"_id": tension_id},
        {"$set": datos}
    )