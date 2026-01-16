"""
Rutas para el chatbot
"""
from flask import Blueprint, request, jsonify
from controllers.chatController import process_chat_message
from utils.logger import logger

# Crear Blueprint
chat_bp = Blueprint('chat', __name__)


@chat_bp.route('/api/chat', methods=['POST', 'OPTIONS'])
def chat():
    """
    Endpoint principal del chatbot
    Recibe un mensaje del frontend y devuelve una respuesta
    """
    # Manejar peticiones preflight OPTIONS
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        # Verificar Content-Type
        if not request.is_json:
            logger.warning("❌ Content-Type inválido")
            return jsonify({
                'success': False,
                'error': 'Content-Type debe ser application/json'
            }), 400
        
        # Obtener datos del request
        data = request.get_json()
        
        if not data:
            logger.warning("❌ No se recibieron datos")
            return jsonify({
                'success': False,
                'error': 'No se recibieron datos en el body'
            }), 400
        
        # Procesar el mensaje
        response, status_code = process_chat_message(data)
        
        return jsonify(response), status_code
        
    except Exception as e:
        logger.error(f"❌ Error en endpoint /api/chat: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Error procesando la petición: {str(e)}'
        }), 500
