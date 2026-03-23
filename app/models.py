from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base # Agregamos "app." adelante

class Task(Base):
    __tablename__ = "tasks" # Así se llamará la tabla en la DB

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False) # El título no puede ser nulo
    description = Column(String, default="Sin descripción")
    is_completed = Column(Boolean, default=False) # Por defecto, la tarea no está hecha
