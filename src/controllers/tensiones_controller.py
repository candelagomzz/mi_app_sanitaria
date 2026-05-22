class TensionesController:
    def __init__(self, service):
        self.service = service

    def listar_tensiones_por_paciente(self, paciente_id):
        return self.service.listar_por_paciente(paciente_id)

    def crear_tension(
        self,
        paciente_id,
        sistolica,
        diastolica,
        metodo,
        sitio,
        brazalete,
        dispositivo,
        estado,
        fecha,
        valoracion,
        valor_en_rango
    ):
        return self.service.alta(
            paciente_id,
            sistolica,
            diastolica,
            metodo,
            sitio,
            brazalete,
            dispositivo,
            estado,
            fecha,
            valoracion,
            valor_en_rango
        )

    def eliminar_tension(self, tension_id):
        return self.service.baja(tension_id)