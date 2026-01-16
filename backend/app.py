"""
Backend GreenRank - Chatbot Server
Servidor Flask para recibir peticiones del frontend WordPress
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import os
from dotenv import load_dotenv
from routes.chat import chat_bp
from utils.logger import logger

# Cargar variables de entorno
load_dotenv()

# Inicializar Flask
app = Flask(__name__)

# Configurar CORS de manera más permisiva
allowed_origins_env = os.getenv('ALLOWED_ORIGIN', '*')

# Convertir string de orígenes separados por coma a lista
if allowed_origins_env == '*':
    allowed_origins = '*'
else:
    # Soportar múltiples orígenes separados por coma
    allowed_origins = [origin.strip() for origin in allowed_origins_env.split(',')]

# Configuración completa de CORS
CORS(app,
     resources={
         r"/api/*": {
             "origins": allowed_origins,
             "methods": ["GET", "POST", "OPTIONS"],
             "allow_headers": ["Content-Type", "Authorization"],
             "expose_headers": ["Content-Type"],
             "supports_credentials": False,
             "max_age": 3600
         }
     })

logger.info(f"🔐 CORS configurado para: {allowed_origins}")

# Registrar Blueprints
app.register_blueprint(chat_bp)

# Health check endpoint
@app.route('/health', methods=['GET', 'OPTIONS'])
def health_check():
    """Endpoint para verificar que el servidor está funcionando"""
    if request.method == 'OPTIONS':
        return '', 204
    return jsonify({
        'status': 'ok',
        'message': 'Backend GreenRank funcionando correctamente',
        'mode': 'test' if os.getenv('FLASK_DEBUG') == 'True' else 'production'
    }), 200


@app.route('/', methods=['GET', 'OPTIONS'])
def index():
    """Endpoint raíz con información del servidor"""
    if request.method == 'OPTIONS':
        return '', 204
    return jsonify({
        'name': 'GreenRank Chatbot Backend',
        'version': '1.0.0',
        'status': 'running',
        'endpoints': {
            'health': '/health',
            'chat': '/api/chat (POST)'
        }
    }), 200


# Middleware para logging de peticiones
@app.before_request
def log_request_info():
    """Log de cada petición recibida"""
    from flask import request
    logger.debug(f"📨 {request.method} {request.path} - {request.remote_addr}")


# Middleware para logging de respuestas
@app.after_request
def log_response_info(response):
    """Log de cada respuesta enviada"""
    from flask import request
    logger.debug(f"📤 {request.method} {request.path} - Status: {response.status_code}")
    return response


# Manejo de errores global
@app.errorhandler(404)
def not_found(error):
    """Manejo de rutas no encontradas"""
    logger.warning(f"⚠️  Ruta no encontrada: {error}")
    return jsonify({
        'success': False,
        'error': 'Ruta no encontrada',
        'message': 'El endpoint solicitado no existe'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Manejo de errores internos del servidor"""
    logger.error(f"❌ Error interno del servidor: {error}")
    return jsonify({
        'success': False,
        'error': 'Error interno del servidor',
        'message': 'Ocurrió un error inesperado'
    }), 500


if __name__ == '__main__':
    # Configuración del servidor
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True') == 'True'
    
    logger.info("=" * 60)
    logger.info("🚀 Iniciando Backend GreenRank Chatbot")
    logger.info("=" * 60)
    logger.info(f"🌐 Puerto: {port}")
    logger.info(f"🔧 Debug: {debug}")
    logger.info(f"🌍 Modo: {'Desarrollo' if debug else 'Producción'}")
    logger.info(f"📡 Endpoint principal: http://localhost:{port}/api/chat")
    logger.info("=" * 60)
    
    # Iniciar servidor
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
