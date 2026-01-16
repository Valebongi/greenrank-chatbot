"""
Validadores para las peticiones del chatbot
"""
import os
from typing import Tuple, Optional

MAX_MESSAGE_LENGTH = int(os.getenv('MAX_MESSAGE_LENGTH', '500'))

def validate_message(message: Optional[str]) -> Tuple[bool, Optional[str]]:
    """
    Valida el mensaje del usuario
    
    Args:
        message: Mensaje a validar
        
    Returns:
        Tupla (es_valido, mensaje_error)
    """
    # Verificar que el mensaje existe
    if message is None:
        return False, "El campo 'message' es requerido"
    
    # Verificar que no esté vacío
    if not message or not message.strip():
        return False, "El mensaje no puede estar vacío"
    
    # Verificar longitud máxima
    if len(message) > MAX_MESSAGE_LENGTH:
        return False, f"El mensaje no puede exceder {MAX_MESSAGE_LENGTH} caracteres"
    
    return True, None
