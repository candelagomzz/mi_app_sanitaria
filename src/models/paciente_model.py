class Paciente:
    def __init__(self, _id, nombre, apellido, genero, fecha_nacimiento):
        self._id = _id
        self.nombre = nombre
        self.apellido = apellido
        self.genero = genero
        self.fecha_nacimiento = fecha_nacimiento

    def to_dict(self):
        return {
            "_id": self._id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "género": self.genero,
            "fechaNacimiento": self.fecha_nacimiento
        }