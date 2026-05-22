from src.configuracion.db import get_db

db = get_db()
collection = db["pacientes"]

def obtener_pacientes():
    return list(collection.find())

def crear_paciente(data):
    return collection.insert_one(data)

def eliminar_paciente(paciente_id):
    return collection.delete_one({"_id": paciente_id})

def actualizar_paciente(paciente_id, datos):
    return collection.update_one(
        {"_id": paciente_id},
        {"$set": datos}
    )