class TareaNoEncontrada(Exception):

    def __init__(self, id: int) -> None:
        super().__init__(f"No se encontró la tarea con el id: {id}")