from pydantic import BaseModel
from typing import Optional

# Clase base con lo que comparten todas las tareas
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: bool = False

# Clase para cuando el usuario CREA una tarea (pide los mismos datos)
class TaskCreate(TaskBase):
    pass

# Clase para cuando la API RESPONDE (incluye el ID que genera la base de datos)
class Task(TaskBase):
    id: int

    class Config:
        from_attributes = True # Esto permite que Pydantic lea modelos de SQLAlchemy
