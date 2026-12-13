from pydantic import BaseModel, Field

class TareaRequest(BaseModel):
    titulo: str = Field(min_length=3, max_length=100)
    realizada: bool