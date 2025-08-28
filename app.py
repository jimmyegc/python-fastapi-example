from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Libro(BaseModel):
    titulo: str
    autor: str 
    paginas: int 
    editorial: Optional[str]

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

@app.get("/libros/{id}")
def mostrar_libro(id: int):
    return { "data": id }

@app.post("/libros")
def insertar_libro(libro: Libro):
    return { "message": f"Libro {libro.titulo} ha sido insertado."}