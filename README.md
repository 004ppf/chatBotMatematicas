# Chatbot Educativo de Operaciones con Fracciones

Un chatbot inteligente desarrollado con FastAPI que ayuda a los estudiantes a aprender operaciones con fracciones (suma, resta, multiplicación y división).

## Características

- ✅ **120+ casos de entrenamiento** con operaciones de fracciones
- ✅ **Clasificación automática de errores** usando Machine Learning
- ✅ **Retroalimentación personalizada** para cada tipo de error
- ✅ **API REST completa** con documentación automática
- ✅ **Deployment en Render** listo para producción

## Operaciones Soportadas

- ➕ **Suma de fracciones**
- ➖ **Resta de fracciones**
- ✖️ **Multiplicación de fracciones**
- ➗ **División de fracciones**

## Tipos de Errores Detectados

1. **Error de suma de numeradores** - Sumar numeradores directamente
2. **Error de suma de denominadores** - Sumar denominadores incorrectamente
3. **Error de simplificación** - No simplificar el resultado
4. **Error de conversión a mixto** - Problemas con números mixtos
5. **Error de operación incorrecta** - Usar reglas de otra operación
6. **Error de signo** - Problemas con signos negativos
7. **Error de denominador común** - No encontrar MCM
8. **Error de multiplicación cruzada** - Errores en división

## Endpoints de la API

### 🎯 Clasificar Respuesta

```http
POST /clasificar/
```

**Body:**

```json
{
  "pregunta": "¿Cuánto es 3/4 + 1/2?",
  "respuesta_estudiante": "4/6"
}
```

**Respuesta:**

```json
{
  "tipo_error": "Error de suma de numeradores",
  "retroalimentacion": "Recuerda que para sumar fracciones necesitas un denominador común...",
  "respuesta_correcta": "5/4"
}
```

### 🎲 Pregunta Aleatoria

```http
GET /pregunta_aleatoria/
```

### 📊 Estadísticas

```http
GET /estadisticas/
```

### 📚 Documentación

```http
GET /docs
```

## Instalación Local

1. **Clonar el repositorio:**

```bash
git clone <tu-repositorio>
cd ChatBot
```

2. **Instalar dependencias:**

```bash
pip install -r requirements.txt
```

3. **Ejecutar la aplicación:**

```bash
uvicorn main:app --reload
```

4. **Abrir en el navegador:**

```
http://localhost:8000/docs
```

## Deployment en Render

1. **Conectar repositorio** en Render
2. **Configurar servicio web** con:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. **Deploy automático** - Render detectará el `render.yaml`

## Ejemplo de Uso

```python
import requests

# Obtener pregunta aleatoria
pregunta = requests.get("https://tu-app.onrender.com/pregunta_aleatoria/").json()

# Enviar respuesta del estudiante
respuesta = requests.post("https://tu-app.onrender.com/clasificar/", json={
    "pregunta": pregunta["pregunta"],
    "respuesta_estudiante": "3/4"
}).json()

print(f"Tipo de error: {respuesta['tipo_error']}")
print(f"Retroalimentación: {respuesta['retroalimentacion']}")
```

## Tecnologías Utilizadas

- **FastAPI** - Framework web moderno y rápido
- **Scikit-learn** - Machine Learning para clasificación
- **Pandas** - Manipulación de datos
- **Uvicorn** - Servidor ASGI
- **Render** - Plataforma de deployment

## Estructura del Proyecto

```
ChatBot/
├── main.py              # Aplicación principal
├── requirements.txt     # Dependencias
├── render.yaml         # Configuración de Render
└── README.md           # Documentación
```

## Contribuciones

¡Las contribuciones son bienvenidas! Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT.
