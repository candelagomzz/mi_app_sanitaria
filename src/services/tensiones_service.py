import uuid

from src.repositories.tensiones_repo import (
    obtener_tensiones,
    obtener_tensiones_por_paciente,
    crear_tension,
    actualizar_tension,
    eliminar_tension
)


def listar():
    return obtener_tensiones()


def listar_por_paciente(paciente_id):
    return obtener_tensiones_por_paciente(paciente_id)


def alta(paciente_id, sistolica, diastolica, metodo, sitio,
         brazalete, dispositivo, estado, fecha, valoracion):
    valor_en_rango = sistolica < 140 and diastolica < 90
    datos = {
        "_id": str(uuid.uuid4()),
        "id_paciente": paciente_id,
        "valores": {
            "sistolica": sistolica,
            "diastolica": diastolica,
            "metodo": metodo,
            "sitio": sitio,
            "brazalete": brazalete,
            "dispositivo": dispositivo
        },
        "estado": estado,
        "fecha": fecha,
        "valoracion": valoracion,
        "valor_en_rango": valor_en_rango
    }
    return crear_tension(datos)


def modificar(tension_id, paciente_id, sistolica, diastolica, metodo, sitio,
              brazalete, dispositivo, estado, fecha, valoracion):
    valor_en_rango = sistolica < 140 and diastolica < 90
    datos = {
        "id_paciente": paciente_id,
        "valores": {
            "sistolica": sistolica,
            "diastolica": diastolica,
            "metodo": metodo,
            "sitio": sitio,
            "brazalete": brazalete,
            "dispositivo": dispositivo
        },
        "estado": estado,
        "fecha": fecha,
        "valoracion": valoracion,
        "valor_en_rango": valor_en_rango
    }
    return actualizar_tension(tension_id, datos)


def baja(tension_id):
    return eliminar_tension(tension_id)


def media_tensiones(paciente_id, ultimas_n=None):
    """Devuelve (media_sistolica, media_diastolica) para un paciente.
    Si ultimas_n es un entero, solo considera las últimas n tomas."""
    tensiones = obtener_tensiones_por_paciente(paciente_id)
    tensiones = sorted(tensiones, key=lambda t: t.get("fecha"))

    if ultimas_n is not None:
        tensiones = tensiones[-ultimas_n:]

    if not tensiones:
        return None, None

    sistolicas = [t["valores"]["sistolica"] for t in tensiones]
    diastolicas = [t["valores"]["diastolica"] for t in tensiones]

    return (
        round(sum(sistolicas) / len(sistolicas), 1),
        round(sum(diastolicas) / len(diastolicas), 1)
    )


def ultima_toma(paciente_id):
    """Devuelve el documento de la última toma de un paciente o None."""
    tensiones = obtener_tensiones_por_paciente(paciente_id)
    if not tensiones:
        return None
    return sorted(tensiones, key=lambda t: t.get("fecha"))[-1]