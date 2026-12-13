from pydantic import BaseModel

from mi_servicio.application.dto.result.tarea_result import TareaResult

class TareaResponse(BaseModel):
    id: int
    titulo: str
    realizada: bool
    resumen: str 

    @classmethod
    def from_(cls, tarea: TareaResult) -> "TareaResponse":
        return TareaResponse(id=tarea.id,
                         titulo=tarea.titulo,
                         realizada=tarea.hecha,
                         resumen=f"{tarea.titulo}: {tarea.hecha}")