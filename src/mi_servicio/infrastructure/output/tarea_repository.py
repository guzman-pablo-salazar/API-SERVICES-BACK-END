from mi_servicio.domain.model.tarea import Tarea
from mi_servicio.domain.repository.tarea_repository import TareaRepository

class TareaRepositoryEnMemoria(TareaRepository):
    db: dict[int, Tarea] = {}

    def guardar(self, tarea: Tarea) -> Tarea: 
        id: int =  max(self.db, default=0) + 1
        tarea.id = id
        self.db[id] = tarea
        return self.db[id]

    def eliminar(self, tarea: Tarea) -> None: 
        del self.db[tarea.id]

    def actualizar(self, tarea_actual:Tarea, tarea: Tarea) -> Tarea:
        tarea.id = tarea_actual.id
        id: int = tarea_actual.id
        self.db[id] = tarea
        return self.db[id]

    def buscar_por_id(self, id: int) -> Tarea: 
        return self.db.get(id)

    def buscar_todas(self) -> list[Tarea]: 
        return list(self.db.values())