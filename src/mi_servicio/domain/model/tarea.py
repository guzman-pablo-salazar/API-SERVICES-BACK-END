from dataclasses import dataclass

@dataclass
class Tarea:
    titulo: str
    hecha: bool
    id: int | None = None

    def completar(self) -> None:
        self.hecha = True
