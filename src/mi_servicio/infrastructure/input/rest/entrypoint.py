from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from mi_servicio.application.service.sevices import (
    BuscarTareaService,
    CrearTareaService,
    EliminarTareaService,
    ListarTareaService,
    ReemplazarTareaService,
)
from mi_servicio.domain.exception.exception import TareaNoEncontrada
from mi_servicio.infrastructure.input.rest.request.tarea_request import TareaRequest
from mi_servicio.infrastructure.input.rest.response.tarea_response import TareaResponse
from mi_servicio.infrastructure.output.tarea_repository import TareaRepositoryEnMemoria

from mi_servicio.application.dto.command.tarea_command import TareaNueva
from mi_servicio.application.dto.result.tarea_result import TareaResult         

app = FastAPI()


tarea_repository = TareaRepositoryEnMemoria()
crear_tarea_service: CrearTareaService = CrearTareaService(tarea_repository)
buscar_tarea_service: BuscarTareaService = BuscarTareaService(tarea_repository)
listar_tarea_service: ListarTareaService = ListarTareaService(tarea_repository)
reemplazar_tarea_service: ReemplazarTareaService = ReemplazarTareaService(tarea_repository)
eliminar_tarea_service: EliminarTareaService = EliminarTareaService(tarea_repository)

@app.exception_handler(TareaNoEncontrada)
def tarea_no_encontrada_handler(request: Request, exc: TareaNoEncontrada):
    return JSONResponse(
        status_code=404,
        content={"detalle": str(exc)}
    )


@app.post("/tareas", status_code= 201)
def crear_tarea(tarea_request: TareaRequest) -> TareaResponse:
    tarea_nueva: TareaNueva = TareaNueva(titulo=tarea_request.titulo, hecha=tarea_request.realizada)
    tarea_creada: TareaResult = crear_tarea_service.crear_tarea(tarea_nueva)
    return TareaResponse.from_(tarea_creada)

@app.get("/tareas/{id}")
def buscar_tarea(id: int) -> TareaResponse:
    tarea_creada: TareaResult = buscar_tarea_service.buscar_tarea(id)
    return TareaResponse.from_(tarea_creada)

@app.get("/tareas")
def listar_tareas() -> list[TareaResponse]:
    tareas: list[TareaResult] = listar_tarea_service.listar_tarea()
    return [TareaResponse.from_(tarea) for tarea in tareas]

@app.put("/tareas/{id}")
def reemplazar_tarea(id: int, tarea_request: TareaRequest) -> TareaResponse:
    tarea_nueva: TareaNueva = TareaNueva(titulo=tarea_request.titulo, hecha=tarea_request.realizada)
    tarea_reemplazada: TareaResult = reemplazar_tarea_service.reemplazar_tarea(id, tarea_nueva)
    return TareaResponse.from_(tarea_reemplazada)

@app.delete("/tareas/{id}", status_code= 204)
def eliminar_tarea(id: int) -> None:
    eliminar_tarea_service.eliminar_tarea(id)


"""


@app.get("/tareas")
def listar_tareas() -> list:
    return list(tareas.values())


@app.put("/tareas/{id}")
def reemplazar_tarea(id:int, tarea:TareaNueva) -> dict:
    buscar_tarea(id)
    tareas[id] = {"id": id, **tarea.model_dump()}
    return tareas[id]

@app.delete("/tareas/{id}", status_code= 204)
def eliminar_tarea(id: int) :
    buscar_tarea(id)
    del tareas[id]

"""