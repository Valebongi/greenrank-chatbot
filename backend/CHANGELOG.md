# Changelog - Backend GreenRank

Registro de cambios del backend del chatbot GreenRank.

---

## [1.1.2] - 2026-01-16

### Agregado - Backend

#### Nuevos Ejemplos SEO
- **Ejemplo 2: Inti Raymi**
  - Respuesta SEO completa para la fiesta del Sol
  - H1, meta description, contenido optimizado
  - 4 propuestas de artículos para blog
  - Keywords y estrategia de link building específica

- **Ejemplo 3: Cosmovisión Andina**
  - Respuesta SEO completa sobre Pachamama y cultura andina
  - H1, meta description, contenido optimizado
  - 4 propuestas de artículos para blog
  - Keywords y estrategia de link building específica

#### Sistema de Detección Inteligente
- Detección automática del tema basada en palabras clave:
  - `qhapaq`, `camino inca`, `ñan` → Ejemplo Qhapaq Ñan
  - `inti raymi`, `inti`, `fiesta del sol` → Ejemplo Inti Raymi
  - `cosmovision`, `cosmovisión`, `pachamama` → Ejemplo Cosmovisión Andina
- Respuesta por defecto (Qhapaq Ñan) si no se detecta tema específico

### Modificado

#### Backend
- **chatController.py**:
  - Agregadas constantes `SEO_INTI_RAYMI_RESPONSE` y `SEO_COSMOVISION_RESPONSE`
  - Mejorada función `generate_response()` con lógica de detección de temas
  - Logging detallado de qué ejemplo se está usando

- **test.http**:
  - Agregados tests #13 y #14 para nuevos ejemplos SEO
  - Renombrado test #12 con descripción más específica

### Documentación
- Creado archivo `MENSAJES_PRUEBA_SEO.md` con:
  - Mensajes exactos para probar cada ejemplo
  - Guía de testing completa
  - Palabras clave de detección documentadas
  - Solución de problemas comunes

---

## [1.1.1] - 2026-01-16

### Modificado - Frontend

#### Chatbot HTML (chatbot-greenrank.html)
- **Mejoras Visuales:**
  - Header más compacto (padding reducido de 20px a 12px)
  - Título reducido de 24px a 18px
  - Subtítulo reducido de 14px a 12px
  - Altura del historial de mensajes aumentada de 400px a 500px

- **Efecto de Escritura Tipo IA:**
  - Implementado efecto de escritura letra por letra
  - Velocidad de escritura: 15ms por carácter
  - Cursor parpadeante durante la escritura
  - Animación de cursor con efecto blink
  - El cursor desaparece automáticamente al terminar de escribir

- **Mejoras Responsive:**
  - Altura ajustada para móviles (450px)
  - Tamaños de fuente del header ajustados para móviles

---

## [1.1.0] - 2026-01-16

### Agregado

#### Funcionalidad de Adaptación SEO (PatchAI)
- Nueva detección automática de solicitudes de optimización SEO
- Respuesta hardcodeada completa con formato profesional incluyendo:
  - H1 optimizado para SEO
  - Meta Description
  - Contenido optimizado con keywords semánticas
  - Propuestas de 4 artículos para blog
  - Etiquetas para sitemap XML
  - Estrategia de link building (interno y externo)
  - Tip adicional sobre optimización de imágenes

#### Trigger para activación
La funcionalidad SEO se activa cuando el mensaje del usuario contiene:
- `patchAI` o `patchai`
- `adaptar`
- `texto` o `titulo`

Ejemplo de mensaje válido:
```
Hola patchAI, necesito adaptar este texto a estándares globales para aumentar su visibilidad: Titulo: ..., Texto: ...
```

### Modificado

#### Controllers
- **chatController.py**:
  - Agregada constante `SEO_ADAPTATION_RESPONSE` con respuesta predefinida
  - Modificada función `generate_response()` para detectar solicitudes SEO
  - Implementada lógica de detección de palabras clave múltiples

#### Documentación
- **README.md**:
  - Actualizada sección de endpoints con ejemplo de adaptación SEO
  - Agregada documentación sobre estado del prototipo
  - Mejorada sección de integración con WordPress
  - Agregados ejemplos de código para frontend

- **test.http**:
  - Agregado test case #12 para funcionalidad de adaptación SEO

#### App Principal
- **app.py**:
  - Agregado import de `request` de Flask (bugfix)

---

## [1.0.0] - 2026-01-08

### Inicial
- Implementación base del backend con Flask
- Sistema de respuestas hardcodeadas por palabras clave
- Endpoints básicos: `/health`, `/api/chat`
- Integración con CORS para WordPress
- Sistema de logging
- Validación de mensajes
- Estructura modular (routes, controllers, utils)

---

## Notas de Desarrollo

### Funcionalidades Pendientes
- [ ] Integración con IA real (Google Gemini o similar)
- [ ] Procesamiento dinámico de textos del usuario
- [ ] Generación personalizada de respuestas SEO
- [ ] Sistema de caché para respuestas
- [ ] Rate limiting
- [ ] Autenticación de usuarios

### Limitaciones del Prototipo Actual
- Las respuestas SEO son siempre las mismas (ejemplo del Qhapaq Ñan)
- No se procesa el contenido real del usuario
- No hay persistencia de conversaciones
- No hay análisis real de SEO

---

## Formato de Versionado

Seguimos [Semantic Versioning](https://semver.org/):
- **MAJOR**: Cambios incompatibles en la API
- **MINOR**: Nueva funcionalidad compatible con versiones anteriores
- **PATCH**: Correcciones de bugs compatibles
