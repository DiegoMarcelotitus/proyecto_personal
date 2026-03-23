from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# Importamos usando la ruta de la carpeta "app"
from app import crud, models, schemas, database 


app = FastAPI(title=" API de Tareas ")

# Crea las tablas si no existen
models.Base.metadata.create_all(bind=database.engine)

# Dependencia para conectar a la DB
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()
@app.get("/")
def home():
    return {"mensaje": "¡Bienvenido a mi API de tareas!"}

# RUTA 1: Crear una tarea (POST)
@app.post("/tasks/", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db=db, task=task)

# RUTA 2: Leer todas las tareas (GET)
@app.get("/tasks/", response_model=List[schemas.Task])
def read_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tasks = crud.get_tasks(db, skip=skip, limit=limit)
    return tasks

# RUTA 3: Leer una tarea específica por ID (GET)
@app.get("/tasks/{task_id}", response_model=schemas.Task)
def read_task(task_id: int, db: Session = Depends(get_db)):
    db_task = crud.get_task(db, task_id=task_id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return db_task
# RUTA 4: Eliminar una tarea por ID (DELETE)
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    success = crud.delete_task(db, task_id=task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return {"message": "Tarea eliminada con éxito"}