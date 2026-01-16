# 🚀 Inicio Rápido - Backend GreenRank

## ⚡ 3 Pasos para empezar

### 1️⃣ Instalar dependencias

**Windows:**
```bash
install.bat
```

**Linux/Mac:**
```bash
chmod +x install.sh && ./install.sh
```

### 2️⃣ Iniciar el servidor

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh && ./start.sh
```

### 3️⃣ Verificar que funciona

Abre en tu navegador: **http://localhost:5000/health**

Deberías ver:
```json
{
  "status": "ok",
  "message": "Backend GreenRank funcionando correctamente",
  "mode": "test"
}
```

---

## 🧪 Probar el chatbot

### Opción 1: Con REST Client (VS Code)

1. Instala la extensión "REST Client" en VS Code
2. Abre el archivo `test.http`
3. Haz clic en "Send Request" sobre cualquier endpoint

### Opción 2: Con cURL

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\":\"Hola\",\"timestamp\":\"2026-01-08T10:30:00.000Z\"}"
```

### Opción 3: Con tu navegador

Abre la consola del navegador (F12) y ejecuta:

```javascript
fetch('http://localhost:5000/api/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    message: 'Hola, ¿qué tal?',
    timestamp: new Date().toISOString()
  })
})
.then(r => r.json())
.then(data => console.log(data));
```

---

## 🔌 Integrar con WordPress

1. Abre el archivo `wordpress-integration.html`
2. Copia todo su contenido
3. Pégalo en tu WordPress:
   - **Opción A**: Módulo "Code" de Divi
   - **Opción B**: `functions.php` de tu tema
   - **Opción C**: Plugin "Code Snippets"

4. Ajusta la URL si es necesario:
```javascript
const BACKEND_URL = 'http://localhost:5000/api/chat';
```

---

## 📚 Documentación completa

Para más detalles, consulta [README.md](README.md)

---

## ❓ Problemas comunes

### El puerto 5000 ya está en uso

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <número_del_proceso> /F
```

**Linux/Mac:**
```bash
lsof -ti:5000 | xargs kill -9
```

### Error de CORS

Edita el archivo `.env` y cambia:
```env
ALLOWED_ORIGIN=https://tu-dominio-wordpress.com
```

---

## ✅ Estado actual

- ✅ Servidor funcional en `http://localhost:5000`
- ✅ Respuestas predefinidas por palabras clave
- ✅ Listo para integrar con WordPress
- ⏳ Pendiente: Conectar API de IA (futuro)

---

**¡Listo para usar! 🎉**
