### Garage de ideas | Crea una API con Python en menos de 5 minutos (Fast API)

[Tutorial](https://youtu.be/J0y2tjBz2Ao?si=ugFWNZPphpmS36Tm)

Ejecutar:

```
fastapi & uvicorn main:app --reload`
```

API en 5 líneas.

```
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index:
  return { "message": "Hola mundo!"}

```
