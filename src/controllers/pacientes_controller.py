class PacientesController:
    def __init__(self, service):
        self.service = service

    def listar_pacientes(self):
        return self.service.listar()

    def crear_paciente(self, nombre, apellido, genero, fecha_nacimiento):
        return self.service.alta(nombre, apellido, genero, fecha_nacimiento)

    def eliminar_paciente(self, paciente_id):
        return self.service.baja(paciente_id)