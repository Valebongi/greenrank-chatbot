# Instrucciones de Integración del Chatbot GreenRank

## Archivo Creado

Se ha creado el archivo `chatbot-greenrank.html` en la raíz del proyecto con el chatbot completamente funcional y listo para integrar en WordPress.

---

## Configuración Necesaria

### 1. **Configurar URL del Backend**

Abre el archivo [chatbot-greenrank.html](chatbot-greenrank.html) y busca esta línea (aproximadamente línea 372):

```javascript
const URL_BACKEND = 'https://greenrank-backend.onrender.com/api/chat';
```

**Reemplázala con tu URL real de Render:**
```javascript
const URL_BACKEND = 'https://TU-BACKEND.onrender.com/api/chat';
```

### 2. **Configurar CORS en el Backend**

Antes de desplegar a Render, actualiza el archivo `.env` en el backend:

```env
ALLOWED_ORIGIN=https://rankagile.com,https://www.rankagile.com
```

Si necesitas agregar más dominios, sepáralos con comas.

---

## Integración en WordPress

### Opción 1: Página Completa (Recomendado para testing)

1. Ve a tu panel de WordPress
2. Crea una nueva página
3. Usa el editor HTML/Código
4. Copia y pega **TODO** el contenido de `chatbot-greenrank.html`
5. Publica la página

### Opción 2: Integración en Divi (Custom Code Module)

1. Edita tu página con Divi Builder
2. Agrega un módulo "Código" (Code Module)
3. Copia y pega el contenido de `chatbot-greenrank.html`
4. Asegúrate de que el módulo permita HTML completo

### Opción 3: Widget Flotante (Avanzado)

Si quieres un chatbot flotante en todas las páginas:

1. Ve a **Apariencia > Personalizar > CSS Adicional**
2. Agrega el código del archivo `chatbot-greenrank.html` pero modifica los estilos para hacerlo flotante:

```css
#contenedor-chat {
    position: fixed;
    bottom: 20px;
    right: 20px;
    width: 400px;
    max-width: 90vw;
    z-index: 999999;
}
```

3. Luego agrega el HTML en **Apariencia > Widgets** o en el footer.php de tu tema

---

## Problemas Comunes y Soluciones

### Error de CORS

**Síntoma:**
```
Access to fetch at 'http://localhost:5000/api/chat' from origin 'https://rankagile.com'
has been blocked by CORS policy
```

**Solución:**
1. Verifica que `ALLOWED_ORIGIN` en `.env` incluya tu dominio de WordPress
2. Reinicia el servidor backend después de cambiar `.env`
3. Si estás en Render, agrega la variable de entorno en el dashboard

### El backend no responde

**Síntoma:**
```
Failed to fetch
```

**Solución:**
1. Verifica que la URL del backend esté correcta
2. Asegúrate de que el backend esté corriendo (revisa Render dashboard)
3. Prueba la URL del backend directamente en Postman

### Funciones no definidas

**Síntoma:**
```
agregarMensajeBot is not defined
```

**Solución:**
- Ya está corregido en el nuevo archivo `chatbot-greenrank.html`
- Asegúrate de usar el archivo completo, no fragmentos

---

## Testing del Chatbot

### 1. Test Local (con backend en localhost)

```javascript
const URL_BACKEND = 'http://localhost:5000/api/chat';
```

Luego abre `chatbot-greenrank.html` directamente en tu navegador.

### 2. Test en WordPress (con backend en Render)

```javascript
const URL_BACKEND = 'https://tu-backend.onrender.com/api/chat';
```

Sube el código a WordPress y prueba desde tu sitio.

### 3. Mensajes de Prueba

Prueba estos mensajes para verificar la funcionalidad:

**Chat básico:**
- "Hola"
- "¿Qué servicios ofrecen?"
- "Ayuda"

**Adaptación SEO (patchAI):**
```
Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: El Qhapaq Ñan, Texto: El Qhapaq Ñan fue una red de caminos construida por el Imperio Inca.
```

---

## Personalización del Chatbot

### Cambiar colores

Busca en los estilos CSS y modifica:

```css
/* Color principal del header */
#chat-header {
    background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
}

/* Color de los botones */
#boton-enviar {
    background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
}
```

### Cambiar botones rápidos

Busca la sección de botones y modifica:

```html
<button class="boton-rapido" data-mensaje="Tu mensaje aquí">
    &#x1f33f; Tu Texto
</button>
```

### Cambiar mensaje de bienvenida

Busca al final del JavaScript:

```javascript
setTimeout(function() {
    agregarMensajeBot('Tu mensaje de bienvenida personalizado aquí');
}, 500);
```

---

## Deploy a Producción

### Checklist antes de desplegar:

- [ ] URL del backend actualizada en el HTML
- [ ] CORS configurado con el dominio correcto en `.env`
- [ ] Backend desplegado en Render y funcionando
- [ ] Variables de entorno configuradas en Render
- [ ] Probado localmente con Postman
- [ ] Probado desde WordPress en ambiente de staging

### Variables de entorno en Render:

```
PORT=5000
FLASK_ENV=production
FLASK_DEBUG=False
ALLOWED_ORIGIN=https://rankagile.com,https://www.rankagile.com
MAX_MESSAGE_LENGTH=500
```

---

## Soporte Técnico

Si tienes problemas:

1. Revisa la consola del navegador (F12) para ver errores
2. Verifica los logs del backend en Render
3. Prueba el endpoint directamente con Postman
4. Revisa que CORS esté correctamente configurado

---

## Próximos Pasos

Una vez que el chatbot funcione correctamente:

1. Considera agregar más respuestas hardcodeadas
2. Implementa la IA real (Google Gemini u otra)
3. Agrega persistencia de conversaciones
4. Implementa rate limiting
5. Agrega analytics para rastrear las interacciones

---

## Archivo Modificados

### Backend:
- `backend/app.py` - CORS mejorado para múltiples orígenes
- `backend/.env` - Configuración de CORS actualizada
- `backend/controllers/chatController.py` - Funcionalidad SEO agregada
- `backend/test.http` - Test SEO agregado
- `backend/README.md` - Documentación actualizada
- `backend/CHANGELOG.md` - Registro de cambios

### Frontend:
- `chatbot-greenrank.html` - **NUEVO** - Chatbot completo y funcional

---

**Versión:** 1.1.0
**Fecha:** 2026-01-16
**Estado:** Listo para producción (prototipo)
