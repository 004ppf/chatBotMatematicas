"""
Configuración de la API para el Chatbot de Operaciones con Fracciones
"""
from fastapi import FastAPI
from pydantic import BaseModel
from chatbot import clasificar_respuesta

# 1. Crear FastAPI
app = FastAPI(title="Chatbot Educativo de Operaciones con Fracciones")

# 2. Esquema de entrada
class RespuestaEntrada(BaseModel):
    pregunta: str
    respuesta_estudiante: str

# 3. Ruta principal
@app.post("/clasificar/")
def clasificar_error(entrada: RespuestaEntrada):
    return clasificar_respuesta(entrada.pregunta, entrada.respuesta_estudiante)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)