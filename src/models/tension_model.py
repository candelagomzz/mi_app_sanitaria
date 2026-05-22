class Tension:
    def __init__(
        self,
        _id,
        id_paciente,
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
        self._id = _id
        self.id_paciente = id_paciente
        self.sistolica = sistolica
        self.diastolica = diastolica
        self.metodo = metodo
        self.sitio = sitio
        self.brazalete = brazalete
        self.dispositivo = dispositivo
        self.estado = estado
        self.fecha = fecha
        self.valoracion = valoracion
        self.valor_en_rango = valor_en_rango

    def to_dict(self):
        return {
            "_id": self._id,
            "id_paciente": self.id_paciente,
            "valores": {
                "sistolica": self.sistolica,
                "diastolica": self.diastolica,
                "metodo": self.metodo,
                "sitio": self.sitio,
                "brazalete": self.brazalete,
                "dispositivo": self.dispositivo
            },
            "estado": self.estado,
            "fecha": self.fecha,
            "valoracion": self.valoracion,
            "valor_en_rango": self.valor_en_rango
        }