class Lista:
    def __init__(self, _id, paciente_id, fecha_hora, servicio, estado):
        self._id = _id
        self.paciente_id = paciente_id
        self.fecha_hora = fecha_hora
        self.servicio = servicio
        self.estado = estado

    def to_dict(self):
        return {
            "_id": self._id,
            "paciente_id": self.paciente_id,
            "fecha_hora": self.fecha_hora,
            "servicio": self.servicio,
            "estado": self.estado
        }