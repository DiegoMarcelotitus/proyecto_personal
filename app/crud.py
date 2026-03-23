from sqlalchemy.orm import Session
from app import models, schemas # Agregamos "app." adelante


# Función para LEER una tarea por su ID
def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()

# Función para LEER todas las tareas
def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Task).offset(skip).limit(limit).all()

# Función para CREAR una tarea nueva
def create_task(db: Session, task: schemas.TaskCreate):
    # Transformamos el esquema de Pydantic a un modelo de SQLAlchemy
    db_task = models.Task(
        title=task.title,
        description=task.description,
        is_completed=task.is_completed
    )
    db.add(db_task)       # Lo preparamos para guardar
    db.commit()            # Guardamos los cambios en el archivo .db
    db.refresh(db_task)    # Actualizamos el objeto con el ID que le dio la DB
    return db_task
# Función para delete una tarea por su ID
def delete_task(db: Session, task_id: int):
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task:
        db.delete(db_task)
        db.commit()
        return True
    return False