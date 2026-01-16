# 📡 PROMPT PARA EL EQUIPO DE FRONTEND - Integración Backend Chatbot

## 🎯 Resumen Ejecutivo

El backend del chatbot GreenRank está **funcionando y listo para recibir peticiones**. Este documento contiene toda la información necesaria para establecer la comunicación entre tu frontend WordPress/Divi y nuestro backend.

---

## ✅ Estado del Backend

- **URL Base:** `http://localhost:5000`
- **Estado:** ✅ Funcionando
- **Modo:** Desarrollo (respuestas predefinidas, sin IA conectada aún)
- **CORS:** Configurado y habilitado

---

## 📡 Especificaciones de la API

### Endpoint Principal: Chat

**URL:** `POST http://localhost:5000/api/chat`

**Headers requeridos:**
```
Content-Type: application/json
```

**Formato de la petición (Request):**
```json
{
  "message": "Texto de la pregunta del usuario",
  "timestamp": "2026-01-08T10:30:00.000Z"
}
```

**Formato de la respuesta exitosa (Response 200):**
```json
{
  "success": true,
  "response": "Esta es la respuesta del chatbot.",
  "timestamp": "2026-01-08T10:30:01.000Z"
}
```

**Formato de respuesta de error (Response 400/500):**
```json
{
  "success": false,
  "error": "Descripción del error",
  "timestamp": "2026-01-08T10:30:01.000Z"
}
```

---

## 🔧 Validaciones que Realiza el Backend

El backend valida automáticamente:

1. ✅ **Content-Type:** Debe ser `application/json`
2. ✅ **Campo "message":** Es obligatorio
3. ✅ **Mensaje no vacío:** No puede ser `""` o solo espacios
4. ✅ **Longitud máxima:** 500 caracteres

**Si alguna validación falla, recibirás un error 400 con el detalle.**

---

## 💻 Código JavaScript para Integrar

### Opción 1: Función Simple (Recomendada)

```javascript
/**
 * Envía un mensaje al backend del chatbot
 * @param {string} message - Mensaje del usuario
 * @returns {Promise<string>} - Respuesta del chatbot
 */
async function sendMessageToBackend(message) {
  const BACKEND_URL = 'http://localhost:5000/api/chat';
  
  try {
    const response = await fetch(BACKEND_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message,
        timestamp: new Date().toISOString()
      })
    });
    
    const data = await response.json();
    
    if (data.success) {
      return data.response;
    } else {
      console.error('Error del backend:', data.error);
      throw new Error(data.error);
    }
    
  } catch (error) {
    console.error('Error de conexión con el backend:', error);
    throw error;
  }
}

// Ejemplo de uso:
sendMessageToBackend('Hola, ¿qué tal?')
  .then(response => {
    console.log('Respuesta:', response);
    // Aquí mostrarías la respuesta en tu UI
  })
  .catch(error => {
    console.error('Error:', error);
    // Aquí manejarías el error en tu UI
  });
```

### Opción 2: Con Manejo Completo de Errores

```javascript
async function sendMessageToBackend(message) {
  const BACKEND_URL = 'http://localhost:5000/api/chat';
  
  // Validación previa del mensaje
  if (!message || !message.trim()) {
    return {
      success: false,
      error: 'El mensaje no puede estar vacío'
    };
  }
  
  if (message.length > 500) {
    return {
      success: false,
      error: 'El mensaje no puede exceder 500 caracteres'
    };
  }
  
  try {
    const response = await fetch(BACKEND_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message: message.trim(),
        timestamp: new Date().toISOString()
      })
    });
    
    // Verificar si la respuesta es OK
    if (!response.ok) {
      const errorData = await response.json();
      return {
        success: false,
        error: errorData.error || `Error del servidor: ${response.status}`
      };
    }
    
    const data = await response.json();
    return data;
    
  } catch (error) {
    console.error('Error de conexión:', error);
    return {
      success: false,
      error: 'No se pudo conectar con el servidor. Por favor, verifica que el backend esté funcionando.'
    };
  }
}

// Uso con manejo completo:
const result = await sendMessageToBackend('Hola');

if (result.success) {
  mostrarMensajeEnChat('bot', result.response);
} else {
  mostrarError(result.error);
}
```

### Opción 3: Con jQuery (si lo usas)

```javascript
function sendMessageToBackend(message) {
  return $.ajax({
    url: 'http://localhost:5000/api/chat',
    type: 'POST',
    contentType: 'application/json',
    data: JSON.stringify({
      message: message,
      timestamp: new Date().toISOString()
    }),
    success: function(data) {
      if (data.success) {
        return data.response;
      } else {
        console.error('Error:', data.error);
      }
    },
    error: function(xhr, status, error) {
      console.error('Error de conexión:', error);
    }
  });
}
```

---

## 🎨 UI/UX - Widget Completo Listo para Usar

Hemos preparado un widget completo con HTML, CSS y JavaScript que puedes copiar directamente:

**Archivo:** `wordpress-integration.html`

Este archivo incluye:
- ✅ HTML del widget del chatbot
- ✅ Estilos CSS modernos y responsive
- ✅ JavaScript funcional conectado al backend
- ✅ Animaciones y transiciones
- ✅ Manejo de errores
- ✅ Indicador de "escribiendo..."

**Simplemente cópialo y pégalo en WordPress.**

---

## 🧪 Cómo Probar la Conexión

### 1. Verificar que el backend está funcionando

Abre en tu navegador: `http://localhost:5000/health`

Deberías ver:
```json
{
  "status": "ok",
  "message": "Backend GreenRank funcionando correctamente",
  "mode": "test"
}
```

### 2. Probar desde la consola del navegador

Abre la consola de tu navegador (F12) y ejecuta:

```javascript
fetch('http://localhost:5000/api/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    message: 'Hola',
    timestamp: new Date().toISOString()
  })
})
.then(r => r.json())
.then(data => console.log(data));
```

Deberías ver algo como:
```json
{
  "success": true,
  "response": "¡Hola! 👋 Bienvenido a GreenRank...",
  "timestamp": "2026-01-08T12:30:01.000Z"
}
```

### 3. Mensajes de prueba

Prueba con estos mensajes para ver respuestas diferentes:

| Mensaje | Tipo de respuesta |
|---------|-------------------|
| `"Hola"` | Saludo personalizado |
| `"¿Qué es GreenRank?"` | Info sobre la plataforma |
| `"Sostenibilidad"` | Info sobre sostenibilidad |
| `"Ayuda"` | Mensaje de ayuda |
| `"Gracias"` | Agradecimiento |
| `"Adiós"` | Despedida |
| `"Cualquier otro mensaje"` | Respuesta por defecto |

---

## ⚠️ Posibles Errores y Soluciones

### Error: "Failed to fetch" o "Network error"

**Causa:** El backend no está corriendo.

**Solución:** 
```bash
cd backend
start.bat    # Windows
./start.sh   # Linux/Mac
```

### Error: "CORS policy"

**Causa:** El dominio de WordPress no está permitido.

**Solución:** Avísanos tu dominio para agregarlo al `.env`:
```env
ALLOWED_ORIGIN=https://tu-dominio-wordpress.com
```

### Error: "El mensaje no puede estar vacío"

**Causa:** Estás enviando un mensaje vacío o solo espacios.

**Solución:** Valida el mensaje en el frontend antes de enviarlo:
```javascript
if (!message || !message.trim()) {
  alert('Por favor, escribe un mensaje');
  return;
}
```

### Error: "El mensaje no puede exceder 500 caracteres"

**Causa:** El mensaje es muy largo.

**Solución:** Limita el input a 500 caracteres:
```html
<input maxlength="500" />
```

### Error: "Content-Type debe ser application/json"

**Causa:** No estás enviando el header correcto.

**Solución:** Asegúrate de incluir:
```javascript
headers: {
  'Content-Type': 'application/json'
}
```

---

## 📱 Consideraciones para Responsive

El widget incluido es completamente responsive y se adapta a:
- 📱 Móviles (< 480px)
- 📱 Tablets (480px - 768px)
- 💻 Desktop (> 768px)

---

## 🚀 Flujo de Trabajo Recomendado

1. **Paso 1:** Usuario escribe mensaje en el input
2. **Paso 2:** Validar mensaje en el frontend (no vacío, max 500 chars)
3. **Paso 3:** Mostrar mensaje del usuario en el chat UI
4. **Paso 4:** Mostrar indicador de "escribiendo..."
5. **Paso 5:** Enviar petición al backend con `sendMessageToBackend()`
6. **Paso 6:** Esperar respuesta
7. **Paso 7:** Ocultar indicador de "escribiendo..."
8. **Paso 8:** Mostrar respuesta del bot en el chat UI
9. **Paso 9:** Si hay error, mostrar mensaje de error amigable

---

## 🎯 Ejemplo Completo de Implementación

```javascript
// Elementos del DOM
const chatInput = document.getElementById('chat-input');
const sendButton = document.getElementById('send-button');
const messagesContainer = document.getElementById('messages');

// Función para agregar mensaje al chat
function addMessageToChat(sender, text) {
  const messageDiv = document.createElement('div');
  messageDiv.className = `message ${sender}`;
  messageDiv.textContent = text;
  messagesContainer.appendChild(messageDiv);
  messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Función para mostrar indicador de carga
function showTypingIndicator() {
  const indicator = document.createElement('div');
  indicator.id = 'typing-indicator';
  indicator.className = 'message bot typing';
  indicator.textContent = 'Escribiendo...';
  messagesContainer.appendChild(indicator);
  messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// Función para ocultar indicador de carga
function hideTypingIndicator() {
  const indicator = document.getElementById('typing-indicator');
  if (indicator) indicator.remove();
}

// Función principal para enviar mensaje
async function handleSendMessage() {
  const message = chatInput.value.trim();
  
  // Validar mensaje
  if (!message) {
    alert('Por favor, escribe un mensaje');
    return;
  }
  
  if (message.length > 500) {
    alert('El mensaje no puede exceder 500 caracteres');
    return;
  }
  
  // Deshabilitar input mientras se procesa
  chatInput.disabled = true;
  sendButton.disabled = true;
  
  // Mostrar mensaje del usuario
  addMessageToChat('user', message);
  
  // Limpiar input
  chatInput.value = '';
  
  // Mostrar indicador de carga
  showTypingIndicator();
  
  try {
    // Enviar al backend
    const response = await fetch('http://localhost:5000/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: message,
        timestamp: new Date().toISOString()
      })
    });
    
    const data = await response.json();
    
    // Ocultar indicador
    hideTypingIndicator();
    
    // Mostrar respuesta
    if (data.success) {
      addMessageToChat('bot', data.response);
    } else {
      addMessageToChat('bot', `Error: ${data.error}`);
    }
    
  } catch (error) {
    hideTypingIndicator();
    addMessageToChat('bot', 'Lo siento, no pude conectar con el servidor.');
    console.error('Error:', error);
  }
  
  // Rehabilitar input
  chatInput.disabled = false;
  sendButton.disabled = false;
  chatInput.focus();
}

// Event listeners
sendButton.addEventListener('click', handleSendMessage);
chatInput.addEventListener('keypress', (e) => {
  if (e.key === 'Enter') handleSendMessage();
});
```

---

## 📊 Monitoreo y Debugging

### Ver logs del backend

En la terminal donde está corriendo el backend verás logs como:

```
2026-01-08 12:51:10 - chatbot-backend - INFO - ✉️  Mensaje recibido: 'Hola'
2026-01-08 12:51:10 - chatbot-backend - INFO - ✅ Respuesta generada exitosamente
```

### Debugging en el frontend

Agrega logs en tu código:

```javascript
console.log('Enviando mensaje:', message);
console.log('Respuesta recibida:', data);
console.log('Tiempo de respuesta:', Date.now() - startTime, 'ms');
```

---

## 🔄 Siguiente Fase: Integración con IA

**Estado actual:** El backend responde con mensajes predefinidos.

**Próximo paso:** Cuando estés listo, el backend se conectará con:
- OpenAI GPT-4
- Google Gemini
- Anthropic Claude
- u otra IA de tu elección

**Importante:** Tu código del frontend **NO necesitará cambios**. La API seguirá siendo la misma.

---

## 🆘 Soporte

Si tienes problemas:

1. Verifica que el backend esté corriendo: `http://localhost:5000/health`
2. Revisa la consola del navegador (F12) para ver errores
3. Revisa los logs del backend en la terminal
4. Consulta la sección "Posibles Errores y Soluciones" arriba

---

## ✅ Checklist para el Frontend

Antes de empezar, asegúrate de:

- [ ] El backend está corriendo en `http://localhost:5000`
- [ ] Puedes acceder a `http://localhost:5000/health` en tu navegador
- [ ] Has probado la conexión desde la consola del navegador
- [ ] Tienes claro el formato de request y response
- [ ] Has decidido si usar el widget completo o crear tu propio UI
- [ ] Conoces los posibles errores y cómo manejarlos

---

## 🎉 ¡Listo para Integrar!

Todo está preparado y funcionando. El backend está esperando tus peticiones.

**URL del backend:** `http://localhost:5000/api/chat`  
**Estado:** ✅ Activo y funcionando  
**Documentación completa:** Ver `README.md` en la carpeta del backend

**¡Éxito con la integración! 🚀**

---

**Contacto:** Si necesitas cambios en el backend o tienes preguntas, avísame.

**Última actualización:** 8 de enero de 2026
