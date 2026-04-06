class Tarea:
    def __init__(self, descripcion, completada=False):
        self.descripcion = descripcion
        self.completada = completada

    def marcar_completada(self):
        self.completada = True

    def to_dict(self):
        return {"descripcion": self.descripcion, "completada": self.completada}

    @staticmethod
    def from_dict(data):
        return Tarea(data["descripcion"], data["completada"])

    def __str__(self):
        estado = "✔" if self.completada else "✗"
        return f"[{estado}] {self.descripcion}"
