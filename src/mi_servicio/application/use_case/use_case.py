from typing import Protocol

from mi_servicio.application.dto.command.tarea_command import TareaNueva
from mi_servicio.application.dto.result.tarea_result import TareaResult


class CrearTareaUseCase(Protocol):
    def crear_tarea(self, tarea: TareaNueva) -> TareaResult:
        pass

class BuscarTareaUseCase(Protocol):
    def buscar_tarea(self, id: int) -> TareaResult:
        pass

class ListarTareaUseCase(Protocol):
    def listar_tarea(self) -> list[TareaResult]:
        pass

class ReemplazarTareaUseCase(Protocol):
    def reemplazar_tarea(self, id: int, tarea: TareaNueva) -> TareaResult:
        pass

class EliminarTareaUseCase(Protocol):
    def eliminar_tarea(self, id: int) -> None:
        pass
