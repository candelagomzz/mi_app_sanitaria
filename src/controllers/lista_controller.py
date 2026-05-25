class ListaController:
    def __init__(self, service):
        self.service = service

    def listar(self):
        return self.service.listar()

    def listar_pendientes(self, servicio):
        return self.service.listar_pendientes(servicio)

    def crear_solicitud(self, paciente_id, fecha_hora, servicio):
        return self.service.alta(paciente_id, fecha_hora, servicio)

    def cambiar_estado(self, solicitud_id, estado):
        return self.service.cambiar_estado(solicitud_id, estado)

    def eliminar_solicitud(self, solicitud_id):
        return self.service.baja(solicitud_id)