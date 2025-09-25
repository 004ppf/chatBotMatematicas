"""
Chatbot Educativo de Operaciones con Fracciones
"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Dataset simple con casos de fracciones
data = pd.DataFrame([
    {
        "pregunta": "¿Cuánto es 1/2 + 1/4?",
        "respuesta_estudiante": "2/6",
        "respuesta_correcta": "3/4",
        "tipo_error": "Error de suma directa",
        "retroalimentacion": "No puedes sumar directamente numeradores y denominadores. Necesitas un denominador común: 1/2 = 2/4, entonces 2/4 + 1/4 = 3/4."
    },
    {
        "pregunta": "¿Cuánto es 1/3 + 1/6?",
        "respuesta_estudiante": "2/9",
        "respuesta_correcta": "1/2",
        "tipo_error": "Error de suma directa",
        "retroalimentacion": "Para sumar fracciones necesitas denominador común. 1/3 = 2/6, entonces 2/6 + 1/6 = 3/6 = 1/2."
    },
    {
        "pregunta": "¿Cuánto es 2/3 - 1/6?",
        "respuesta_estudiante": "1/3",
        "respuesta_correcta": "1/2",
        "tipo_error": "Error de resta directa",
        "retroalimentacion": "Para restar fracciones necesitas denominador común. 2/3 = 4/6, entonces 4/6 - 1/6 = 3/6 = 1/2."
    },
    {
        "pregunta": "¿Cuánto es 1/2 * 1/3?",
        "respuesta_estudiante": "1/5",
        "respuesta_correcta": "1/6",
        "tipo_error": "Error de multiplicación",
        "retroalimentacion": "Para multiplicar fracciones, multiplica numeradores y denominadores: (1*1)/(2*3) = 1/6."
    },
    {
        "pregunta": "¿Cuánto es 1/2 ÷ 1/4?",
        "respuesta_estudiante": "1/8",
        "respuesta_correcta": "2",
        "tipo_error": "Error de división",
        "retroalimentacion": "Para dividir fracciones, multiplica por el recíproco: 1/2 ÷ 1/4 = 1/2 * 4/1 = 4/2 = 2."
    },
    {
        "pregunta": "¿Cuánto es 3/4 + 1/8?",
        "respuesta_estudiante": "4/12",
        "respuesta_correcta": "7/8",
        "tipo_error": "Error de suma directa",
        "retroalimentacion": "Necesitas denominador común. 3/4 = 6/8, entonces 6/8 + 1/8 = 7/8."
    }
])

# Modelo
X = data["respuesta_estudiante"]
y = data["tipo_error"]

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

model = MultinomialNB()
model.fit(X_vec, y)

def clasificar_respuesta(pregunta, respuesta_estudiante):
    """Clasifica la respuesta del estudiante y proporciona retroalimentación"""
    fila = data[data["pregunta"] == pregunta]
   
    if fila.empty:
        return {"error": "Pregunta no encontrada en el dataset."}

    respuesta_correcta = fila["respuesta_correcta"].iloc[0]
   
    if respuesta_estudiante.strip() == respuesta_correcta.strip():
        return {
            "tipo_error": "Ninguno",
            "retroalimentacion": "¡Excelente! Tu respuesta es correcta."
        }

    entrada_vec = vectorizer.transform([respuesta_estudiante])
    tipo_error = model.predict(entrada_vec)[0]
   
    retro = data[data["tipo_error"] == tipo_error]["retroalimentacion"].iloc[0]
   
    return {
        "tipo_error": tipo_error,
        "retroalimentacion": retro
    }
