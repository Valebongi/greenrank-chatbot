# 🤖 Backend GreenRank - Chatbot Server

Backend en Python/Flask para chatbot, diseñado para integrarse con WordPress + Divi.

**Estado actual:** Modo de prueba con respuestas predefinidas (sin IA conectada).

---

## 📋 Requisitos

- Python 3.9+
- pip (gestor de paquetes de Python)

---

## 🚀 Instalación

### 1. Crear entorno virtual

```bash
python -m venv venv
```

### 2. Activar el entorno virtual

**Windows:**
```bash
.\venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

El archivo `.env` ya está creado con valores por defecto. Puedes modificarlo según tus necesidades:

```env
PORT=5000
ALLOWED_ORIGIN=http://localhost
MAX_MESSAGE_LENGTH=500
```
ALLOWED_ORIGINS=https://tu-dominio-wordpress.com
```

### 5. Obtener API Key de Gemini

1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Crea una API Key
3. Cópiala en tu archivo `.env`

## 🏃 Ejecutar el servidor

```bash
python app.py
```

El servidor estará disponible en: `http://localhost:5000`

## 📡 Endpoints

### Health Check
```http
GET /health
```

**Respuesta:**
```json
{
  "status": "ok",
  "message": "Backend GreenRank funcionando correctamente",
  "mode": "test"
}
```

### Chat (Básico)
```http
POST /api/chat
Content-Type: application/json

{
  "message": "¿Cómo puedo ser más sostenible?"
}
```

**Respuesta:**
```json
{
  "success": true,
  "response": "Respuesta del chatbot...",
  "timestamp": "2026-01-16T10:30:00.000Z"
}
```

### Adaptación de Texto SEO (PatchAI)

**Funcionalidad especial:** El backend detecta automáticamente solicitudes de adaptación SEO cuando el mensaje incluye las palabras clave `patchAI`, `adaptar` y `texto/titulo`.

```http
POST /api/chat
Content-Type: application/json

{
  "message": "Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: El Qhapaq Ñan, Texto: El Qhapaq Ñan fue una red de caminos construida por el Imperio Inca."
}
```

**Respuesta:**
```json
{
  "success": true,
  "response": "¡Perfecto! He optimizado tu contenido...\n\n🔹 H1 Optimizado\n...\n🔹 Meta Description\n...\n🔹 Contenido Optimizado\n...\n🔹 Propuestas de Contenido para Blog\n...\n🔹 Etiquetas para Sitemap XML\n...\n🔹 Estrategia de Link Building\n...",
  "timestamp": "2026-01-16T10:30:00.000Z"
}
```

La respuesta incluye:
- ✅ H1 optimizado para SEO
- ✅ Meta Description
- ✅ Contenido optimizado con keywords semánticas
- ✅ Propuestas de artículos para blog
- ✅ Etiquetas para sitemap XML
- ✅ Estrategia de link building (interno y externo)

## 🔌 Integración con WordPress

### Ejemplo de código JavaScript para WordPress/Divi:

```javascript
// Función para enviar mensaje al chatbot
async function sendMessageToChatbot(message) {
  try {
    const response = await fetch('https://tu-backend-en-render.onrender.com/api/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message
      })
    });

    const data = await response.json();

    if (data.success) {
      return data.response;
    } else {
      console.error('Error:', data.error);
      return 'Lo siento, hubo un error al procesar tu mensaje.';
    }
  } catch (error) {
    console.error('Error de conexión:', error);
    return 'No se pudo conectar con el servidor.';
  }
}

// Uso básico:
sendMessageToChatbot('Hola, ¿qué es GreenRank?')
  .then(response => {
    console.log('Respuesta del bot:', response);
    // Mostrar en el chat UI
  });

// Ejemplo de solicitud de adaptación SEO:
const userTitle = "El Qhapaq Ñan";
const userText = "El Qhapaq Ñan fue una red de caminos construida por el Imperio Inca.";
const seoMessage = `Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: ${userTitle}, Texto: ${userText}`;

sendMessageToChatbot(seoMessage)
  .then(response => {
    console.log('Optimización SEO:', response);
    // Mostrar las recomendaciones en el UI
  });
```

### Detectar respuesta SEO en el frontend

```javascript
// Función para verificar si la respuesta es de tipo SEO
function isSEOResponse(response) {
  return response.includes('H1 Optimizado') &&
         response.includes('Meta Description') &&
         response.includes('Link Building');
}

// Procesar la respuesta según su tipo
async function processChatMessage(message) {
  const response = await sendMessageToChatbot(message);

  if (isSEOResponse(response)) {
    // Renderizar con formato especial para SEO
    renderSEOResponse(response);
  } else {
    // Renderizar como mensaje de chat normal
    renderChatMessage(response);
  }
}
```

## 🛠️ Desarrollo

### Estructura del proyecto

```
backend/
├── app.py              # Aplicación principal
├── requirements.txt    # Dependencias
├── .env               # Variables de entorno (no versionado)
├── .env.example       # Plantilla de variables
├── .gitignore         # Archivos ignorados
└── README.md          # Documentación
```

### Testing con REST Client

Crea un archivo `test.http` para probar los endpoints:

```http
### Health Check
GET http://localhost:5000/health

### Chat básico
POST http://localhost:5000/api/chat
Content-Type: application/json

{
  "message": "¿Qué es la sostenibilidad?"
}
```

## 🚢 Deploy a Producción (Google Cloud Run)

### 1. Crear Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8080
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:8080"]
```

### 2. Agregar gunicorn a requirements.txt

```txt
gunicorn==21.2.0
```

### 3. Deploy con Cloud Run

```bash
gcloud run deploy greenrank-backend \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_API_KEY=your_key
```

## 📝 Notas

### Estado del Prototipo
- **Modo actual:** Prototipo con respuestas hardcodeadas
- **IA:** No implementada aún (en desarrollo)
- **Funcionalidad SEO:** Respuesta predefinida para demostración
- El texto de entrada en las solicitudes SEO no afecta la respuesta (siempre devuelve el ejemplo del Qhapaq Ñan)

### Producción
- Asegúrate de configurar CORS con los dominios correctos de WordPress
- En producción, usa HTTPS
- Considera implementar rate limiting para evitar abuso
- Monitorea el uso de la API de Gemini para controlar costos cuando se implemente

## 🔐 Seguridad

- Nunca commits el archivo `.env`
- Usa variables de entorno en producción
- Implementa autenticación si es necesario
- Valida todas las entradas del usuario

## 📞 Soporte

Para problemas o preguntas, revisa la documentación de:
- [Google Gemini API](https://ai.google.dev/)
- [Flask](https://flask.palletsprojects.com/)
- [Google Cloud Run](https://cloud.google.com/run)
