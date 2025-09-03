from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

class Libro(BaseModel):
    titulo: str
    autor: str 
    paginas: int 
    editorial: Optional[str] = None

# "Base de datos" en memoria
db: List[Libro] = []

@app.get("/")
def read_root():
    return { "message": "Hola, Pythonianos!" }

# 1. Crear (C de CRUD)
@app.post("/libros")
def insertar_libro(libro: Libro):
    db.append(libro)
    return { "message": f"Libro '{libro.titulo}' ha sido insertado." }

# 2. Leer todos (R de CRUD)
@app.get("/libros")
def obtener_libros():
    return db

# 3. Leer uno por id (posición en la lista)
@app.get("/libros/{id}")
def mostrar_libro(id: int):
    if id < 0 or id >= len(db):
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return db[id]

# 4. Actualizar (U de CRUD)
@app.put("/libros/{id}")
def actualizar_libro(id: int, libro: Libro):
    if id < 0 or id >= len(db):
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    db[id] = libro
    return { "message": f"Libro con id {id} actualizado.", "data": libro }

# 5. Eliminar (D de CRUD)
@app.delete("/libros/{id}")
def eliminar_libro(id: int):
    if id < 0 or id >= len(db):
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    eliminado = db.pop(id)
    return { "message": f"Libro '{eliminado.titulo}' eliminado." }