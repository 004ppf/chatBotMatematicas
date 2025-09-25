"""
Chatbot Educativo de Operaciones con Fracciones
Contiene toda la lógica del chatbot, generación de datos y machine learning
"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import random
import math
from fractions import Fraction

class ChatbotFracciones:
    def __init__(self):
        self.data = None
        self.vectorizer = None
        self.model = None
        self._inicializar_dataset()
        self._entrenar_modelo()
    
    def _inicializar_dataset(self):
        """Genera el dataset de casos de operaciones con fracciones"""
        operaciones = ["+", "-", "*", "/"]
        
        dataset = []
        
        for i in range(120):  # 120 casos para asegurar variedad
            fraccion1 = self._generar_fraccion()
            operacion = random.choice(operaciones)
            fraccion2 = self._generar_fraccion()
            
            # Calcular respuesta correcta
            respuesta_correcta = self._calcular_operacion(fraccion1, operacion, fraccion2)
            
            # Generar respuesta incorrecta del estudiante
            respuesta_estudiante = self._generar_respuesta_incorrecta(fraccion1, operacion, fraccion2, respuesta_correcta)
            
            # Determinar tipo de error
            tipo_error = self._determinar_tipo_error(respuesta_estudiante, respuesta_correcta, operacion)
            
            # Generar retroalimentación
            retroalimentacion = self._generar_retroalimentacion(tipo_error, operacion, fraccion1, fraccion2, respuesta_correcta)
            
            pregunta = f"¿Cuánto es {fraccion1} {operacion} {fraccion2}?"
            
            dataset.append({
                "pregunta": pregunta,
                "respuesta_estudiante": respuesta_estudiante,
                "respuesta_correcta": respuesta_correcta,
                "tipo_error": tipo_error,
                "retroalimentacion": retroalimentacion
            })
        
        self.data = pd.DataFrame(dataset)
    
    def _entrenar_modelo(self):
        """Entrena el modelo de clasificación de errores"""
        X = self.data["respuesta_estudiante"]
        y = self.data["tipo_error"]
        
        self.vectorizer = TfidfVectorizer()
        X_vec = self.vectorizer.fit_transform(X)
        
        self.model = MultinomialNB()
        self.model.fit(X_vec, y)
    
    def _generar_fraccion(self):
        """Genera una fracción aleatoria con numerador y denominador entre 1 y 12"""
        numerador = random.randint(1, 12)
        denominador = random.randint(2, 12)
        return f"{numerador}/{denominador}"
    
    def _calcular_operacion(self, fraccion1, operacion, fraccion2):
        """Calcula la operación entre dos fracciones"""
        try:
            f1 = Fraction(fraccion1)
            f2 = Fraction(fraccion2)
            
            if operacion == "+":
                resultado = f1 + f2
            elif operacion == "-":
                resultado = f1 - f2
            elif operacion == "*":
                resultado = f1 * f2
            elif operacion == "/":
                if f2 == 0:
                    return "Error: División por cero"
                resultado = f1 / f2
            else:
                return "Error: Operación no válida"
            
            return str(resultado)
        except:
            return "Error: Fracción inválida"
    
    def _generar_respuesta_incorrecta(self, fraccion1, operacion, fraccion2, respuesta_correcta):
        """Genera una respuesta incorrecta típica de estudiante"""
        f1 = Fraction(fraccion1)
        f2 = Fraction(fraccion2)
        
        errores_tipicos = [
            # Error de suma de numeradores y denominadores
            lambda: f"{f1.numerator + f2.numerator}/{f1.denominator + f2.denominator}",
            # Error de suma solo numeradores
            lambda: f"{f1.numerator + f2.numerator}/{f1.denominator}",
            # Error de multiplicación directa
            lambda: f"{f1.numerator * f2.numerator}/{f1.denominator * f2.denominator}",
            # Error de división invertida
            lambda: f"{f1.numerator * f2.denominator}/{f1.denominator * f2.numerator}",
            # Error de signo
            lambda: f"-{respuesta_correcta}",
            # Error de simplificación
            lambda: f"{f1.numerator * f2.numerator * 2}/{f1.denominator * f2.denominator * 2}",
            # Error de conversión incorrecta
            lambda: f"{f1.numerator + f2.numerator}/{f1.denominator}",
            # Error de operación incorrecta
            lambda: self._calcular_operacion(fraccion1, "+" if operacion != "+" else "-", fraccion2)
        ]
        
        return random.choice(errores_tipicos)()
    
    def _determinar_tipo_error(self, respuesta_estudiante, respuesta_correcta, operacion):
        """Determina el tipo de error basado en la respuesta del estudiante"""
        try:
            resp_est = Fraction(respuesta_estudiante)
            resp_corr = Fraction(respuesta_correcta)
            
            if resp_est == -resp_corr:
                return "Error de signo"
            elif abs(resp_est) == abs(resp_corr) * 2:
                return "Error de simplificación"
            else:
                return random.choice([
                    "Error de suma de numeradores",
                    "Error de suma de denominadores",
                    "Error de operación incorrecta",
                    "Error de denominador común"
                ])
        except:
            return "Error de formato"
    
    def _generar_retroalimentacion(self, tipo_error, operacion, fraccion1, fraccion2, respuesta_correcta):
        """Genera retroalimentación específica según el tipo de error"""
        retroalimentaciones = {
            "Error de suma de numeradores": f"Recuerda que para sumar fracciones necesitas un denominador común. No puedes sumar directamente los numeradores.",
            "Error de suma de denominadores": f"Los denominadores no se suman. Necesitas encontrar el mínimo común múltiplo para sumar fracciones.",
            "Error de simplificación": f"Tu resultado está correcto pero no está simplificado. La respuesta simplificada es {respuesta_correcta}.",
            "Error de conversión a mixto": f"La respuesta correcta es {respuesta_correcta}. Recuerda simplificar la fracción.",
            "Error de operación incorrecta": f"Revisa la operación. Para {operacion} las reglas son diferentes a otras operaciones.",
            "Error de signo": f"Cuidado con el signo. La respuesta correcta es {respuesta_correcta}.",
            "Error de denominador común": f"Para {operacion} fracciones, necesitas encontrar el denominador común primero.",
            "Error de multiplicación cruzada": f"Para la división, multiplica en cruz: {fraccion1} ÷ {fraccion2} = {fraccion1} × {fraccion2.split('/')[1]}/{fraccion2.split('/')[0]}",
            "Error de formato": "Revisa el formato de tu respuesta. Debe ser una fracción válida como 'a/b'."
        }
        
        return retroalimentaciones.get(tipo_error, "Revisa tu procedimiento paso a paso.")
    
    def clasificar_respuesta(self, pregunta, respuesta_estudiante):
        """Clasifica la respuesta del estudiante y proporciona retroalimentación"""
        fila = self.data[self.data["pregunta"] == pregunta]
       
        if fila.empty:
            return {"error": "Pregunta no encontrada en el dataset."}

        respuesta_correcta = fila["respuesta_correcta"].iloc[0]
       
        if respuesta_estudiante.strip() == respuesta_correcta.strip():
            return {
                "tipo_error": "Ninguno",
                "retroalimentacion": "¡Excelente! Tu respuesta es correcta.",
                "respuesta_correcta": respuesta_correcta
            }

        entrada_vec = self.vectorizer.transform([respuesta_estudiante])
        tipo_error = self.model.predict(entrada_vec)[0]
       
        retro = self.data[self.data["tipo_error"] == tipo_error]["retroalimentacion"].iloc[0]
       
        return {
            "tipo_error": tipo_error,
            "retroalimentacion": retro,
            "respuesta_correcta": respuesta_correcta
        }
    
    def obtener_pregunta_aleatoria(self):
        """Obtiene una pregunta aleatoria del dataset"""
        pregunta_aleatoria = self.data.sample(1).iloc[0]
        return {
            "pregunta": pregunta_aleatoria["pregunta"],
            "id": self.data[self.data["pregunta"] == pregunta_aleatoria["pregunta"]].index[0]
        }
    
    def obtener_estadisticas(self):
        """Obtiene estadísticas del dataset"""
        return {
            "total_casos": len(self.data),
            "operaciones": {
                "suma": len(self.data[self.data["pregunta"].str.contains("\+")]),
                "resta": len(self.data[self.data["pregunta"].str.contains("\-")]),
                "multiplicacion": len(self.data[self.data["pregunta"].str.contains("\*")]),
                "division": len(self.data[self.data["pregunta"].str.contains("/")])
            },
            "tipos_error": self.data["tipo_error"].value_counts().to_dict()
        }
    
    def obtener_dataset(self):
        """Retorna el dataset completo"""
        return self.data
