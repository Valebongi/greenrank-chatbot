# Mensajes de Prueba para Funcionalidad SEO

Este archivo contiene los mensajes exactos que debes escribir en el chatbot para probar cada uno de los ejemplos de optimización SEO.

---

## 📝 Ejemplo 1: Qhapaq Ñan (Camino Inca)

### Mensaje a enviar:
```
Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: El Qhapaq Ñan, Texto: El Qhapaq Ñan fue una red de caminos construida por el Imperio Inca.
```

### También puedes usar:
```
Hola patchAI, necesito adaptar este texto: Titulo: Camino Inca, Texto: El Qhapaq Ñan conectaba todo el imperio.
```

### Palabras clave detectadas:
- `qhapaq`
- `camino inca`
- `ñan`

---

## 📝 Ejemplo 2: Inti Raymi (Fiesta del Sol)

### Mensaje a enviar:
```
Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: El Inti Raymi, Texto: El Inti Raymi es una celebración ancestral que honra al dios Sol.
```

### También puedes usar:
```
Hola patchAI, necesito adaptar este texto: Titulo: Fiesta del Sol, Texto: El Inti Raymi se celebra en Cusco cada año.
```

### Palabras clave detectadas:
- `inti raymi`
- `inti`
- `fiesta del sol`

---

## 📝 Ejemplo 3: Cosmovisión Andina (Pachamama)

### Mensaje a enviar:
```
Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: La cosmovisión andina, Texto: La cosmovisión andina se basa en la relación armoniosa entre el ser humano y la Pachamama.
```

### También puedes usar:
```
Hola patchAI, necesito adaptar este texto: Titulo: Pachamama, Texto: La Pachamama es la Madre Tierra en la cultura andina.
```

### Palabras clave detectadas:
- `cosmovision`
- `cosmovisión`
- `pachamama`

---

## 🧪 Cómo Probar

### Opción 1: Desde el archivo HTML directamente
1. Abre [chatbot-greenrank.html](chatbot-greenrank.html) en tu navegador
2. Asegúrate de que el backend esté corriendo
3. Copia y pega cada uno de los mensajes de prueba
4. Presiona Enter o haz clic en "Enviar"
5. Observa el efecto de escritura y la respuesta específica

### Opción 2: Desde WordPress
1. Sube el código HTML a WordPress
2. Abre la página donde está el chatbot
3. Prueba cada mensaje

### Opción 3: Con REST Client (test.http)
Agrega estos tests al archivo `backend/test.http`:

```http
### Test Inti Raymi
POST http://localhost:5000/api/chat
Content-Type: application/json

{
  "message": "Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: El Inti Raymi, Texto: El Inti Raymi es una celebración ancestral que honra al dios Sol."
}

### Test Cosmovisión Andina
POST http://localhost:5000/api/chat
Content-Type: application/json

{
  "message": "Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: La cosmovisión andina, Texto: La cosmovisión andina se basa en la relación armoniosa entre el ser humano y la Pachamama."
}
```

---

## ✅ Qué Esperar

Cuando envíes cada mensaje, el chatbot debe:

1. ✅ Mostrar tu mensaje en la burbuja verde (lado derecho)
2. ✅ Mostrar un indicador de "escribiendo..." con tres puntos animados
3. ✅ Iniciar el efecto de escritura letra por letra con cursor parpadeante
4. ✅ Mostrar la respuesta SEO completa específica para ese tema
5. ✅ Hacer scroll automático mientras escribe

### Respuestas Esperadas:

| Mensaje contiene | Respuesta que verás |
|-----------------|-------------------|
| "Qhapaq Ñan", "Camino Inca" | Optimización SEO sobre el Qhapaq Ñan |
| "Inti Raymi", "Fiesta del Sol" | Optimización SEO sobre Inti Raymi |
| "Cosmovisión", "Pachamama" | Optimización SEO sobre Cosmovisión Andina |
| Cualquier otro texto con "patchAI" + "adaptar" | Qhapaq Ñan (respuesta por defecto) |

---

## 🎯 Tips para Pruebas

1. **Prueba los 3 ejemplos** para verificar que el sistema detecta correctamente cada tema
2. **Observa el efecto de escritura** - debe verse como si la IA estuviera escribiendo en tiempo real
3. **Verifica el cursor** - debe parpadear mientras escribe y desaparecer al terminar
4. **Revisa el scroll** - debe seguir automáticamente el texto que se está escribiendo
5. **Prueba variaciones** - intenta cambiar el texto pero manteniendo las palabras clave

---

## 📊 Palabras Clave de Detección

El sistema detecta el tema basándose en estas palabras clave en el mensaje:

### Qhapaq Ñan (Ejemplo 1):
- `qhapaq`
- `camino inca`
- `ñan`

### Inti Raymi (Ejemplo 2):
- `inti raymi`
- `inti`
- `fiesta del sol`

### Cosmovisión Andina (Ejemplo 3):
- `cosmovision` o `cosmovisión`
- `pachamama`

**Nota:** La detección NO es case-sensitive (no distingue mayúsculas de minúsculas).

---

## 🐛 Solución de Problemas

### Si no se detecta el ejemplo correcto:
- Verifica que hayas incluido las palabras clave exactas
- Asegúrate de incluir "patchAI" y "adaptar" en el mensaje
- Revisa los logs del backend para ver qué ejemplo se detectó

### Si no aparece el efecto de escritura:
- Verifica que estés usando el archivo HTML actualizado
- Abre la consola del navegador (F12) para ver errores
- Asegúrate de que el backend está respondiendo correctamente

### Si aparece error de conexión:
- Verifica que el backend esté corriendo en http://localhost:5000
- Revisa la configuración de CORS en el archivo `.env`
- Comprueba la URL del backend en el HTML (línea 358)

---

## 📝 Notas Importantes

- Los tres ejemplos están **hardcodeados** - el sistema no procesa el texto real del usuario
- La detección se basa únicamente en **palabras clave** presentes en el mensaje
- Si el mensaje contiene "patchAI" + "adaptar" pero ninguna palabra clave reconocida, se usará el ejemplo por defecto (Qhapaq Ñan)
- Para que funcione, el mensaje DEBE incluir las palabras "patchAI" y "adaptar"

---

**Versión:** 1.1.1
**Fecha:** 2026-01-16
**Ejemplos disponibles:** 3
