"""
API REST para el Chatbot de Operaciones con Fracciones
Contiene solo los endpoints de FastAPI
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from chatbot import ChatbotFracciones

# Inicializar FastAPI
app = FastAPI(
    title="Chatbot Educativo de Operaciones con Fracciones",
    description="API para un chatbot que ayuda a aprender operaciones con fracciones",
    version="1.0.0"
)

# Inicializar el chatbot
chatbot = ChatbotFracciones()

# Modelos de datos
class RespuestaEntrada(BaseModel):
    pregunta: str
    respuesta_estudiante: str

# Endpoints de la API

@app.get("/")
def root():
    """Endpoint raíz con información de la API"""
    return {
        "mensaje": "Chatbot Educativo de Operaciones con Fracciones",
        "version": "1.0.0",
        "endpoints": {
            "clasificar": "/clasificar/",
            "pregunta_aleatoria": "/pregunta_aleatoria/",
            "estadisticas": "/estadisticas/",
            "docs": "/docs"
        }
    }

@app.post("/clasificar/")
def clasificar_error(entrada: RespuestaEntrada):
    """
    Clasifica la respuesta del estudiante y proporciona retroalimentación
    
    - **pregunta**: La pregunta matemática
    - **respuesta_estudiante**: La respuesta que dio el estudiante
    
    Retorna el tipo de error, retroalimentación y respuesta correcta
    """
    try:
        resultado = chatbot.clasificar_respuesta(entrada.pregunta, entrada.respuesta_estudiante)
        return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@app.get("/pregunta_aleatoria/")
def obtener_pregunta_aleatoria():
    """
    Obtiene una pregunta aleatoria del dataset de entrenamiento
    
    Retorna una pregunta del dataset existente con su ID
    """
    try:
        return chatbot.obtener_pregunta_aleatoria()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@app.get("/estadisticas/")
def obtener_estadisticas():
    """
    Obtiene estadísticas del dataset de entrenamiento
    
    Retorna información sobre el número de casos, operaciones y tipos de error
    """
    try:
        return chatbot.obtener_estadisticas()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@app.get("/dataset/")
def obtener_dataset():
    """
    Obtiene el dataset completo de entrenamiento
    
    Retorna todos los casos de entrenamiento del chatbot
    """
    try:
        dataset = chatbot.obtener_dataset()
        return {
            "total_casos": len(dataset),
            "casos": dataset.to_dict('records')
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@app.get("/health/")
def health_check():
    """Endpoint de salud para verificar que la API está funcionando"""
    return {
        "status": "healthy",
        "message": "API funcionando correctamente",
        "chatbot_initialized": chatbot is not None
    }

# Configuración para deployment
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
