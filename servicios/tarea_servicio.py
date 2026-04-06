import json, os
from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self.ruta = "data/tareas.json"
        self.tareas = self.cargar()

    def cargar(self):
        if not os.path.exists(self.ruta):
            return []
        with open(self.ruta,"r") as f:
            return [Tarea.from_dict(t) for t in json.load(f)]

    def guardar(self):
        with open(self.ruta,"w") as f:
            json.dump([t.to_dict() for t in self.tareas], f, indent=4)

    def agregar_tarea(self, desc):
        if desc.strip():
            self.tareas.append(Tarea(desc))
            self.guardar()

    def obtener_tareas(self):
        return self.tareas

    def completar_tarea(self, i):
        if 0 <= i < len(self.tareas):
            self.tareas[i].marcar_completada()
            self.guardar()

    def eliminar_tarea(self, i):
        if 0 <= i < len(self.tareas):
            self.tareas.pop(i)
            self.guardar()
