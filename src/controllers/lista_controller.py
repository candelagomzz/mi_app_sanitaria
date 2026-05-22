class ListaController:
    def __init__(self, service):
        self.service = service

    def listar_todo(self):
        return self.service.listar_todo()

    def listar_por_servicio(self, servicio):
        return self.service.listar_por_servicio(servicio)

    def listar_pendientes(self, servicio):
        return self.service.listar_pendientes(servicio)

    def crear_solicitud(self, datos):
        return self.service.alta_solicitud(datos)

    def cambiar_estado(self, solicitud_id, estado):
        return self.service.cambiar_estado(solicitud_id, estado)

    def eliminar_solicitud(self, solicitud_id):
        return self.service.borrar_solicitud(solicitud_id)

    def buscar_solicitud(self, solicitud_id):
        return self.service.buscar_solicitud(solicitud_id)