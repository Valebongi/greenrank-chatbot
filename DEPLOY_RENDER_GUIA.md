# 🚀 Guía Completa de Deploy a Render

Esta guía te llevará paso a paso para publicar tu backend de GreenRank en Render.

---

## ✅ Paso 1: Crear Repositorio en GitHub

### 1.1 Ir a GitHub
1. Abre tu navegador y ve a https://github.com
2. Inicia sesión con tu cuenta
3. Haz clic en el botón **"+"** en la esquina superior derecha
4. Selecciona **"New repository"**

### 1.2 Configurar el Repositorio
Completa los siguientes campos:

- **Repository name:** `greenrank-chatbot` (o el nombre que prefieras)
- **Description:** `Backend Flask para chatbot GreenRank con optimización SEO`
- **Visibility:**
  - ✅ **Public** (recomendado para Render Free Tier)
  - O **Private** (si tienes plan de pago en Render)
- **Initialize this repository with:**
  - ❌ NO marques ninguna opción (README, .gitignore, license)
  - Ya tenemos estos archivos localmente

### 1.3 Crear el Repositorio
- Haz clic en **"Create repository"**
- Te mostrará una página con comandos de Git

---

## ✅ Paso 2: Conectar tu Proyecto Local con GitHub

### 2.1 Copiar la URL del Repositorio
GitHub te mostrará comandos. Copia la URL que termina en `.git`

Ejemplo:
```
https://github.com/tu-usuario/greenrank-chatbot.git
```

### 2.2 Conectar y Subir el Código

Abre tu terminal en el directorio del proyecto y ejecuta:

```bash
cd "c:\Codigo\IMB\GreenRank"

# Agregar el repositorio remoto (usa TU URL de GitHub)
git remote add origin https://github.com/TU-USUARIO/greenrank-chatbot.git

# Verificar que se agregó correctamente
git remote -v

# Cambiar el nombre de la rama principal a 'main' (opcional pero recomendado)
git branch -M main

# Subir el código a GitHub
git push -u origin main
```

### 2.3 Verificar en GitHub
- Refresca la página de tu repositorio en GitHub
- Deberías ver todos tus archivos subidos

---

## ✅ Paso 3: Crear Cuenta en Render (si no tienes)

### 3.1 Ir a Render
1. Ve a https://render.com
2. Haz clic en **"Get Started"** o **"Sign Up"**

### 3.2 Método de Registro
Puedes registrarte con:
- ✅ **GitHub** (recomendado - más rápido para conectar repos)
- Email
- Google

**Recomendación:** Usa "Continue with GitHub" para autorizar automáticamente el acceso a tus repos.

---

## ✅ Paso 4: Crear Web Service en Render

### 4.1 Desde el Dashboard
1. Una vez dentro de Render, haz clic en **"New +"**
2. Selecciona **"Web Service"**

### 4.2 Conectar el Repositorio
1. Si usaste GitHub para login, verás tus repositorios
2. Si no aparece tu repo:
   - Haz clic en **"Configure account"**
   - Autoriza el acceso a tu repositorio
3. Busca **"greenrank-chatbot"** (o tu nombre de repo)
4. Haz clic en **"Connect"**

### 4.3 Configurar el Web Service

Completa los siguientes campos:

#### Información Básica
- **Name:** `greenrank-backend` (o tu preferencia)
- **Region:** Selecciona la más cercana a tu ubicación
  - `Oregon (US West)` para América
  - `Frankfurt (EU Central)` para Europa
- **Branch:** `main` (o `master` si usaste ese nombre)

#### Build Configuration
- **Root Directory:** `backend`
  - ⚠️ **IMPORTANTE:** Esto le dice a Render que el código está en `/backend`

- **Runtime:** `Python 3`

- **Build Command:**
  ```bash
  pip install -r requirements.txt
  ```

- **Start Command:**
  ```bash
  gunicorn app:app --bind 0.0.0.0:$PORT
  ```

#### Plan
- **Instance Type:** `Free`
  - ⚠️ El plan gratuito se duerme después de 15 minutos de inactividad
  - Tarda ~30 segundos en despertar

### 4.4 NO hagas clic en "Create Web Service" todavía
Primero necesitamos configurar las variables de entorno.

---

## ✅ Paso 5: Configurar Variables de Entorno

### 5.1 Hacer Scroll Hacia Abajo
Busca la sección **"Environment Variables"** o **"Advanced"**

### 5.2 Agregar Variables de Entorno

Haz clic en **"Add Environment Variable"** para cada una:

#### Variable 1: PORT
- **Key:** `PORT`
- **Value:** `5000`

#### Variable 2: FLASK_ENV
- **Key:** `FLASK_ENV`
- **Value:** `production`

#### Variable 3: FLASK_DEBUG
- **Key:** `FLASK_DEBUG`
- **Value:** `False`

#### Variable 4: ALLOWED_ORIGIN
- **Key:** `ALLOWED_ORIGIN`
- **Value:** `https://rankagile.com,https://www.rankagile.com`

⚠️ **IMPORTANTE:** Reemplaza con TUS dominios reales de WordPress.
Separa múltiples dominios con comas (sin espacios).

#### Variable 5: MAX_MESSAGE_LENGTH
- **Key:** `MAX_MESSAGE_LENGTH`
- **Value:** `500`

#### Variable 6: PYTHON_VERSION (opcional)
- **Key:** `PYTHON_VERSION`
- **Value:** `3.11.0`

### 5.3 Resumen de Variables de Entorno

```
PORT=5000
FLASK_ENV=production
FLASK_DEBUG=False
ALLOWED_ORIGIN=https://rankagile.com,https://www.rankagile.com
MAX_MESSAGE_LENGTH=500
PYTHON_VERSION=3.11.0
```

---

## ✅ Paso 6: Crear el Web Service

### 6.1 Revisar Todo
Verifica que:
- ✅ Root Directory = `backend`
- ✅ Runtime = Python 3
- ✅ Build Command = `pip install -r requirements.txt`
- ✅ Start Command = `gunicorn app:app --bind 0.0.0.0:$PORT`
- ✅ Todas las variables de entorno configuradas
- ✅ Plan = Free

### 6.2 Crear el Servicio
- Haz clic en **"Create Web Service"**
- Render comenzará a hacer el deploy automáticamente

### 6.3 Esperar el Deploy
- Verás logs en tiempo real
- El proceso toma aproximadamente 2-3 minutos
- Verás mensajes como:
  ```
  ==> Cloning from https://github.com/tu-usuario/greenrank-chatbot...
  ==> Running build command 'pip install -r requirements.txt'
  ==> Starting service with 'gunicorn app:app --bind 0.0.0.0:$PORT'
  ```

### 6.4 Deploy Exitoso
Cuando veas:
```
==> Your service is live 🎉
```

Tu backend estará disponible en una URL como:
```
https://greenrank-backend-xxxx.onrender.com
```

---

## ✅ Paso 7: Copiar la URL de tu Backend

### 7.1 Encontrar la URL
En la parte superior del dashboard de Render verás tu URL:
```
https://greenrank-backend-xxxx.onrender.com
```

### 7.2 Copiar la URL Completa
- Copia la URL completa incluyendo `/api/chat`:
  ```
  https://greenrank-backend-xxxx.onrender.com/api/chat
  ```

---

## ✅ Paso 8: Actualizar el Frontend

### 8.1 Abrir el Archivo HTML
Abre el archivo `chatbot-greenrank.html` en tu editor

### 8.2 Buscar la Línea 358
Encontrarás:
```javascript
const URL_BACKEND = 'http://localhost:5000/api/chat';
```

### 8.3 Reemplazar con tu URL de Render
```javascript
const URL_BACKEND = 'https://greenrank-backend-xxxx.onrender.com/api/chat';
```

⚠️ **IMPORTANTE:** Reemplaza `xxxx` con tu URL real de Render.

### 8.4 Guardar el Archivo
Guarda los cambios en `chatbot-greenrank.html`

---

## ✅ Paso 9: Probar el Backend

### 9.1 Probar con cURL
Abre tu terminal y ejecuta:

```bash
curl https://greenrank-backend-xxxx.onrender.com/health
```

Deberías ver:
```json
{
  "status": "ok",
  "message": "Backend GreenRank funcionando correctamente",
  "mode": "production"
}
```

### 9.2 Probar el Chat
```bash
curl -X POST https://greenrank-backend-xxxx.onrender.com/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hola"}'
```

Deberías ver una respuesta JSON con `"success": true`.

### 9.3 Probar desde el HTML
1. Abre `chatbot-greenrank.html` en tu navegador
2. Escribe "Hola" en el chat
3. Deberías recibir respuesta del backend

---

## ✅ Paso 10: Subir el Frontend a WordPress

### 10.1 Abrir WordPress
1. Ve al panel de administración de WordPress
2. Navega a **Páginas > Añadir nueva**

### 10.2 Cambiar a Editor HTML
- Cambia al editor HTML/Código (no el visual)
- En Gutenberg: Usa el bloque "HTML personalizado"
- En Classic Editor: Usa la pestaña "Texto"

### 10.3 Pegar el Código
1. Abre `chatbot-greenrank.html`
2. Copia **TODO** el contenido del archivo
3. Pégalo en WordPress

### 10.4 Publicar
- Haz clic en **"Publicar"**
- Ve a la URL de tu página
- Prueba el chatbot

---

## ✅ Paso 11: Probar los 3 Ejemplos SEO

### Ejemplo 1: Qhapaq Ñan
```
Hola patchAI, necesito adaptar este texto: Titulo: Qhapaq Ñan, Texto: Camino Inca.
```

### Ejemplo 2: Inti Raymi
```
Hola patchAI, necesito adaptar este texto: Titulo: Inti Raymi, Texto: Fiesta del Sol.
```

### Ejemplo 3: Cosmovisión Andina
```
Hola patchAI, necesito adaptar este texto: Titulo: Pachamama, Texto: Madre Tierra.
```

---

## 🔧 Solución de Problemas

### Problema 1: Error 503 Service Unavailable
**Causa:** El servicio gratuito se durmió por inactividad.
**Solución:** Espera 30-60 segundos mientras Render lo despierta.

### Problema 2: Error de CORS
**Causa:** Dominio de WordPress no está en ALLOWED_ORIGIN.
**Solución:**
1. Ve a Render Dashboard
2. Selecciona tu servicio
3. Ve a **Environment**
4. Edita `ALLOWED_ORIGIN`
5. Agrega tu dominio: `https://rankagile.com,https://www.rankagile.com`
6. Guarda cambios
7. El servicio se reiniciará automáticamente

### Problema 3: No detecta el ejemplo correcto
**Causa:** Palabras clave incorrectas en el mensaje.
**Solución:** Verifica que incluyas:
- "patchAI"
- "adaptar"
- Palabra clave del tema (inti, pachamama, qhapaq)

### Problema 4: Build Failed en Render
**Causa:** Error en requirements.txt o configuración.
**Solución:**
1. Verifica que `Root Directory` sea `backend`
2. Verifica que `requirements.txt` exista en `/backend`
3. Revisa los logs de build para ver el error específico

---

## 📊 Verificación Final

Marca lo que has completado:

- [ ] Repositorio creado en GitHub
- [ ] Código subido a GitHub
- [ ] Web Service creado en Render
- [ ] Variables de entorno configuradas
- [ ] Deploy exitoso (servicio en estado "Live")
- [ ] URL del backend copiada
- [ ] Frontend actualizado con URL de Render
- [ ] Probado con cURL - endpoint /health
- [ ] Probado con cURL - endpoint /api/chat
- [ ] Probado desde el HTML local
- [ ] Subido a WordPress
- [ ] Probado desde WordPress
- [ ] Probados los 3 ejemplos SEO

---

## 🎉 ¡Listo!

Tu chatbot GreenRank está ahora en producción.

### URLs Importantes:
- **Backend:** https://greenrank-backend-xxxx.onrender.com
- **GitHub:** https://github.com/tu-usuario/greenrank-chatbot
- **Render Dashboard:** https://dashboard.render.com

### Documentos de Referencia:
- [MENSAJES_PRUEBA_SEO.md](MENSAJES_PRUEBA_SEO.md) - Mensajes para probar
- [INSTRUCCIONES_CHATBOT.md](INSTRUCCIONES_CHATBOT.md) - Integración WordPress
- [backend/CHANGELOG.md](backend/CHANGELOG.md) - Historial de cambios
- [backend/README.md](backend/README.md) - Documentación técnica

---

## 📝 Notas Importantes

### Limitaciones del Plan Gratuito de Render:
- ⏰ El servicio se duerme después de 15 minutos sin actividad
- ⏱️ Tarda ~30 segundos en despertar
- 🔄 750 horas gratis al mes (suficiente para prototipos)
- 💾 Recursos limitados de CPU y memoria

### Para Mejorar el Rendimiento:
1. Upgrade a plan de pago (mantiene el servicio siempre activo)
2. Implementa un cron job para hacer ping cada 14 minutos
3. Agrega un loading spinner en el frontend para primera petición

---

**Última actualización:** 2026-01-16
**Versión:** 1.1.2
