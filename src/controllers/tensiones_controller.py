class TensionesController:
    def __init__(self, service):
        self.service = service

    def listar_tensiones(self):
        return self.service.listar()

    def listar_tensiones_por_paciente(self, paciente_id):
        return self.service.listar_por_paciente(paciente_id)

    def crear_tension(self, paciente_id, sistolica, diastolica, metodo,
                      sitio, brazalete, dispositivo, estado, fecha, valoracion):
        return self.service.alta(
            paciente_id, sistolica, diastolica, metodo,
            sitio, brazalete, dispositivo, estado, fecha, valoracion
        )

    def editar_tension(self, tension_id, paciente_id, sistolica, diastolica,
                       metodo, sitio, brazalete, dispositivo, estado, fecha, valoracion):
        return self.service.modificar(
            tension_id, paciente_id, sistolica, diastolica, metodo,
            sitio, brazalete, dispositivo, estado, fecha, valoracion
        )

    def eliminar_tension(self, tension_id):
        return self.service.baja(tension_id)

    def media_tensiones(self, paciente_id, ultimas_n=None):
        return self.service.media_tensiones(paciente_id, ultimas_n)

    def ultima_toma(self, paciente_id):
        return self.service.ultima_toma(paciente_id)