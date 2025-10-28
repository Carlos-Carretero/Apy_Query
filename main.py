from fastapi import FastAPI, Body  # Agregamos Body para el JSON
import uvicorn
from fastapi.middleware.cors import CORSMiddleware  

app = FastAPI()

# Configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],  
)

@app.get("/")
def home():
    return {"mensaje": "Bienvenido a FastAPI sin Pydantic"}

@app.get("/item/{item_id}")
def leer_item(item_id: int, q: str = None, activo: bool = True):
    return {
        "item_id": item_id,
        "q": q,
        "activo": activo
    }

@app.get("/config")
def configuracion(modo: str = "produccion", version: float = 1.0):
    return {"modo": modo, "version": version}


@app.get("/saludo/{nombre}")
def saludo(nombre: str):
    return {"saludo": f"¡Hola, {nombre}!"}

