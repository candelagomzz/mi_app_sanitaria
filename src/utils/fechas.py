from datetime import datetime


def convertir_fecha(fecha_texto, formato="%d/%m/%Y"):
    """
    Convierte texto a datetime.
    """

    return datetime.strptime(fecha_texto, formato)


def convertir_fecha_hora(fecha_texto):
    """
    Convierte fecha y hora a datetime.
    """

    return datetime.strptime(
        fecha_texto,
        "%d/%m/%Y %H:%M"
    )


def formatear_fecha(fecha):
    """
    Convierte datetime a texto dd/mm/yyyy.
    """

    return fecha.strftime("%d/%m/%Y")


def formatear_fecha_hora(fecha):
    """
    Convierte datetime a texto dd/mm/yyyy hh:mm.
    """

    return fecha.strftime("%d/%m/%Y %H:%M")