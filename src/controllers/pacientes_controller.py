class PacientesController:
    def __init__(self, service):
        self.service = service

    def listar_pacientes(self):
        return self.service.listar()

    def obtener_paciente(self, paciente_id):
        return self.service.obtener(paciente_id)

    def crear_paciente(self, nombre, apellido, genero, fecha_nacimiento):
        return self.service.alta(nombre, apellido, genero, fecha_nacimiento)

    def editar_paciente(self, paciente_id, nombre, apellido, genero, fecha_nacimiento):
        return self.service.modificar(paciente_id, nombre, apellido, genero, fecha_nacimiento)

    def eliminar_paciente(self, paciente_id):
        return self.service.baja(paciente_id)