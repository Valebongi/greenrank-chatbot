"""
Controlador para el chatbot
Maneja la lógica de procesamiento de mensajes
"""
from datetime import datetime
from utils.logger import logger
from utils.validators import validate_message

# Respuesta por defecto
DEFAULT_RESPONSE = (
    "Gracias por tu mensaje. Actualmente estoy en modo de prueba y respondo con "
    "mensajes predefinidos. Pronto estaré conectado con inteligencia artificial "
    "para brindarte respuestas personalizadas y útiles. ¿En qué más puedo ayudarte?"
)

# Respuestas simples basadas en palabras clave (opcional)
KEYWORD_RESPONSES = {
    # Saludos y básicos
    'hola': '¡Hola! 👋 Bienvenido a GreenRank. ¿En qué puedo ayudarte hoy?',
    'ayuda': 'Estoy aquí para ayudarte. Puedo brindarte información sobre nuestros servicios, productos, consultoría, gestión de residuos, energía solar, precios y contacto.',
    'adios': '¡Hasta pronto! 👋 Fue un placer conversar contigo.',
    'gracias': '¡De nada! Estoy aquí para ayudarte. 😊',

    # Servicios de GreenRank
    'servicios': '🌱 **Nuestros Servicios:**\n\n• Consultoría en sostenibilidad empresarial\n• Gestión integral de residuos\n• Implementación de energía solar\n• Auditorías ambientales\n• Certificaciones de sostenibilidad\n• Capacitación en prácticas sustentables\n\n¿Te gustaría conocer más detalles sobre algún servicio en particular?',

    'productos': '📦 **Nuestros Productos:**\n\n• Paneles solares de alta eficiencia\n• Sistemas de reciclaje inteligente\n• Contenedores ecológicos\n• Equipos de compostaje\n• Soluciones de ahorro energético\n• Productos de limpieza biodegradables\n\n¿Necesitas información específica sobre algún producto?',

    'consultoria': '💼 **Consultoría Especializada:**\n\nOfrecemos asesoría profesional en:\n\n• Estrategias de sostenibilidad corporativa\n• Reducción de huella de carbono\n• Economía circular\n• Gestión ambiental ISO 14001\n• Planes de acción climática\n• Reportes de sostenibilidad\n\n¿Te gustaría agendar una consulta inicial gratuita?',

    'residuos': '♻️ **Gestión de Residuos:**\n\nSoluciones integrales para:\n\n• Clasificación y separación de residuos\n• Programas de reciclaje empresarial\n• Manejo de residuos peligrosos\n• Reducción en la fuente\n• Compostaje industrial\n• Economía circular de materiales\n\n¿Qué tipo de residuos necesitas gestionar?',

    'energia solar': '⚡ **Energía Solar:**\n\nImplementamos sistemas de:\n\n• Paneles solares fotovoltaicos\n• Calentadores solares de agua\n• Sistemas on-grid y off-grid\n• Monitoreo y mantenimiento\n• Financiamiento disponible\n• ROI garantizado\n\n¿Quieres calcular el ahorro para tu empresa o hogar?',

    'solar': '⚡ **Energía Solar:**\n\nImplementamos sistemas de:\n\n• Paneles solares fotovoltaicos\n• Calentadores solares de agua\n• Sistemas on-grid y off-grid\n• Monitoreo y mantenimiento\n• Financiamiento disponible\n• ROI garantizado\n\n¿Quieres calcular el ahorro para tu empresa o hogar?',

    'precios': '💰 **Información de Precios:**\n\nNuestras tarifas varían según:\n\n• Tipo de servicio o producto\n• Escala del proyecto\n• Duración del contrato\n• Personalización requerida\n\nPara obtener una cotización personalizada:\n📞 Contáctanos directamente\n📧 Escríbenos con los detalles de tu proyecto\n\n¿Te gustaría que un asesor se comunique contigo?',

    'precio': '💰 **Información de Precios:**\n\nNuestras tarifas varían según:\n\n• Tipo de servicio o producto\n• Escala del proyecto\n• Duración del contrato\n• Personalización requerida\n\nPara obtener una cotización personalizada:\n📞 Contáctanos directamente\n📧 Escríbenos con los detalles de tu proyecto\n\n¿Te gustaría que un asesor se comunique contigo?',

    'contacto': '📞 **Contacto:**\n\n¿Cómo prefieres que nos comuniquemos?\n\n📧 Email: contacto@greenrank.com\n📱 WhatsApp: +51 999 999 999\n🏢 Oficina: Lima, Perú\n⏰ Horario: Lun-Vie 9:00-18:00\n\n¿Prefieres que un asesor te contacte directamente?',

    'contactar': '📞 **Contacto:**\n\n¿Cómo prefieres que nos comuniquemos?\n\n📧 Email: contacto@greenrank.com\n📱 WhatsApp: +51 999 999 999\n🏢 Oficina: Lima, Perú\n⏰ Horario: Lun-Vie 9:00-18:00\n\n¿Prefieres que un asesor te contacte directamente?',

    # Temas generales
    'sostenibilidad': '🌍 La sostenibilidad es el equilibrio entre desarrollo económico, cuidado ambiental y bienestar social. En GreenRank, ayudamos a empresas y hogares a implementar prácticas sostenibles que generen impacto positivo.',
    'greenrank': 'GreenRank es una plataforma dedicada a promover prácticas sostenibles y soluciones ambientales. ¡Gracias por tu interés!'
}

# Respuesta predeterminada para adaptación de texto SEO
SEO_ADAPTATION_RESPONSE = """¡Perfecto! He optimizado tu contenido para mejorar su visibilidad en buscadores. Aquí están las recomendaciones:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **H1 Optimizado**
Qhapaq Ñan: el Camino Inca y su importancia histórica en los Andes

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Meta Description**
Conocé qué es el Qhapaq Ñan, el Camino Inca, y su valor histórico y cultural dentro del Imperio Inca.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Contenido Optimizado (SEO + Semántico)**
El Qhapaq Ñan, conocido como el Camino Inca, fue una extensa red vial andina construida por el Imperio Inca para integrar los territorios de los Andes. Esta obra de ingeniería inca permitió la comunicación, el comercio y la organización política del imperio. En la actualidad, el Qhapaq Ñan es reconocido como patrimonio cultural y patrimonio mundial por su valor histórico y cultural.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Propuestas de Contenido para Blog**

📌 **Artículo 1:** "Historia del Qhapaq Ñan: la red de caminos que unió el Imperio Inca"
Enfoque: Historia detallada, construcción, extensión geográfica

📌 **Artículo 2:** "Ingeniería inca: cómo se construyó el Camino Inca"
Enfoque: Técnicas de construcción, materiales, adaptación al terreno

📌 **Artículo 3:** "Qhapaq Ñan hoy: turismo y conservación del patrimonio inca"
Enfoque: Turismo actual, sitios visitables, esfuerzos de conservación

📌 **Artículo 4:** "De los Andes al mundo: el Qhapaq Ñan como Patrimonio Mundial UNESCO"
Enfoque: Reconocimiento internacional, importancia cultural global

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Etiquetas para Sitemap XML**

```xml
<url>
  <loc>https://tudominio.com/qhapaq-nan-camino-inca</loc>
  <changefreq>monthly</changefreq>
  <priority>0.8</priority>
  <lastmod>2026-01-16</lastmod>
</url>
```

Keywords relacionadas: camino inca, qhapaq ñan, imperio inca, red vial andina, ingeniería inca, patrimonio mundial unesco, patrimonio cultural, rutas incas, civilización inca, arqueología andina

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Estrategia de Link Building**

**Links Internos Sugeridos:**
• Historia del Imperio Inca
• Turismo arqueológico en Perú
• Patrimonio de la Humanidad en Latinoamérica
• Rutas turísticas andinas
• Ingeniería en civilizaciones antiguas

**Oportunidades de Backlinks:**
• Sitios de turismo arqueológico
• Blogs de historia latinoamericana
• Portales educativos sobre culturas precolombinas
• Páginas de UNESCO y patrimonio mundial
• Medios especializados en viajes y cultura

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ **Tip adicional:** Considera agregar imágenes optimizadas con alt text descriptivo como "Qhapaq Ñan Camino Inca serpenteando por los Andes" para mejorar aún más el SEO visual.
"""

# Respuesta SEO para Inti Raymi
SEO_INTI_RAYMI_RESPONSE = """¡Perfecto! He optimizado tu contenido para mejorar su visibilidad en buscadores. Aquí están las recomendaciones:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **H1 Optimizado**
Inti Raymi: la fiesta del Sol y su significado cultural en Cusco

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Meta Description**
Descubrí el origen del Inti Raymi, la fiesta del Sol, y su importancia en la tradición inca del Perú.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Contenido Optimizado (SEO + Semántico)**
El Inti Raymi es una celebración ancestral del Perú que honra al dios Inti, el dios Sol en la civilización inca. Esta fiesta del Sol se realiza cada año en la ciudad de Cusco y coincide con el solsticio de invierno. El Inti Raymi representa una de las expresiones más importantes de la tradición inca y de la identidad cultural del país, manteniendo viva la herencia histórica del Perú.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Propuestas de Contenido para Blog**

📌 **Artículo 1:** "Inti Raymi: historia y origen de la fiesta del Sol en el Imperio Inca"
Enfoque: Contexto histórico, significado religioso, celebración original

📌 **Artículo 2:** "Cómo se celebra el Inti Raymi hoy en Cusco: guía completa"
Enfoque: Ceremonia actual, lugares, fechas, recomendaciones turísticas

📌 **Artículo 3:** "El dios Inti y la cosmovisión inca: espiritualidad andina"
Enfoque: Mitología inca, importancia del Sol, otras deidades relacionadas

📌 **Artículo 4:** "Calendario inca: el solsticio de invierno y el Inti Raymi"
Enfoque: Astronomía inca, calendario agrícola, otras festividades

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Etiquetas para Sitemap XML**

```xml
<url>
  <loc>https://tudominio.com/inti-raymi-fiesta-del-sol-cusco</loc>
  <changefreq>monthly</changefreq>
  <priority>0.8</priority>
  <lastmod>2026-01-16</lastmod>
</url>
```

Keywords relacionadas: inti raymi, fiesta del sol, dios inti, cusco peru, celebración inca, solsticio de invierno, tradición inca, festividad andina, turismo cusco, cultura inca

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Estrategia de Link Building**

**Links Internos Sugeridos:**
• Calendario de festividades en Cusco
• Turismo cultural en Perú
• Sitios arqueológicos incas
• Cosmovisión andina y religión inca
• Guía completa de Cusco

**Oportunidades de Backlinks:**
• Portales de turismo en Perú
• Blogs de festividades culturales
• Sitios de turismo espiritual y vivencial
• Medios de cultura latinoamericana
• Guías de viaje especializadas en Sudamérica

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ **Tip adicional:** Incluye imágenes de la ceremonia del Inti Raymi en Sacsayhuamán con alt text como "Ceremonia del Inti Raymi en la fortaleza de Sacsayhuamán Cusco" para mejorar el SEO visual.
"""

# Respuesta SEO para Cosmovisión Andina
SEO_COSMOVISION_RESPONSE = """¡Perfecto! He optimizado tu contenido para mejorar su visibilidad en buscadores. Aquí están las recomendaciones:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **H1 Optimizado**
Cosmovisión andina: significado cultural y relación con la Pachamama

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Meta Description**
Descubrí qué es la cosmovisión andina, su vínculo con la Pachamama y su importancia en la cultura andina del Perú.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Contenido Optimizado (SEO + Semántico)**
La cosmovisión andina es un sistema de pensamiento ancestral de los pueblos originarios del Perú que explica la relación armoniosa entre el ser humano y la Pachamama, también conocida como la Madre Tierra. Esta visión del mundo forma parte de la cultura andina y se basa en valores de equilibrio, respeto por la naturaleza y espiritualidad comunitaria. Hoy, la cosmovisión andina es reconocida como patrimonio cultural y continúa vigente en diversas comunidades del país.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Propuestas de Contenido para Blog**

📌 **Artículo 1:** "Pachamama: la Madre Tierra en la cosmovisión andina"
Enfoque: Significado de la Pachamama, rituales, importancia en la cultura andina

📌 **Artículo 2:** "Principios de la cosmovisión andina: ayni, reciprocidad y equilibrio"
Enfoque: Valores fundamentales, concepto de ayni, vida comunitaria

📌 **Artículo 3:** "La trilogía andina: cóndor, puma y serpiente en la cosmovisión inca"
Enfoque: Símbolos sagrados, interpretación espiritual, representación en el arte

📌 **Artículo 4:** "Cosmovisión andina hoy: vigencia en comunidades del Perú"
Enfoque: Prácticas actuales, preservación cultural, turismo vivencial

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Etiquetas para Sitemap XML**

```xml
<url>
  <loc>https://tudominio.com/cosmovision-andina-pachamama</loc>
  <changefreq>monthly</changefreq>
  <priority>0.8</priority>
  <lastmod>2026-01-16</lastmod>
</url>
```

Keywords relacionadas: cosmovisión andina, pachamama, madre tierra, cultura andina, pueblos originarios peru, pensamiento ancestral, espiritualidad andina, ayni, reciprocidad, patrimonio cultural

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 **Estrategia de Link Building**

**Links Internos Sugeridos:**
• Filosofía y religión inca
• Turismo vivencial en comunidades andinas
• Rituales y ceremonias ancestrales
• Patrimonio inmaterial del Perú
• Agricultura tradicional andina

**Oportunidades de Backlinks:**
• Blogs de antropología cultural
• Sitios de espiritualidad y sabiduría ancestral
• Portales de turismo comunitario
• Medios de ecología y sostenibilidad
• Organizaciones de pueblos originarios

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ **Tip adicional:** Agrega imágenes de ceremonias a la Pachamama y paisajes andinos con alt text descriptivo como "Ofrenda a la Pachamama en ceremonia andina tradicional" para enriquecer el SEO visual.
"""


def generate_response(message: str) -> str:
    """
    Genera una respuesta basada en el mensaje del usuario

    NOTA: Esta función actualmente retorna respuestas predefinidas.
    En el futuro, aquí se realizará la llamada a la API de IA.

    Args:
        message: Mensaje del usuario

    Returns:
        Respuesta generada
    """
    logger.info(f"Generando respuesta para mensaje: '{message[:50]}...'")

    # Convertir a minúsculas para comparación
    message_lower = message.lower().strip()

    # Detectar solicitud de adaptación de texto SEO
    if 'patchai' in message_lower and 'adaptar' in message_lower and ('texto' in message_lower or 'titulo' in message_lower):
        logger.info("Solicitud de adaptación SEO detectada")

        # Detectar qué ejemplo específico usar basándose en palabras clave
        if 'inti raymi' in message_lower or 'inti' in message_lower or 'fiesta del sol' in message_lower:
            logger.info("Ejemplo detectado: Inti Raymi")
            return SEO_INTI_RAYMI_RESPONSE
        elif 'cosmovision' in message_lower or 'cosmovisión' in message_lower or 'pachamama' in message_lower:
            logger.info("Ejemplo detectado: Cosmovisión Andina")
            return SEO_COSMOVISION_RESPONSE
        elif 'qhapaq' in message_lower or 'camino inca' in message_lower or 'ñan' in message_lower:
            logger.info("Ejemplo detectado: Qhapaq Ñan")
            return SEO_ADAPTATION_RESPONSE
        else:
            # Si no se detecta un tema específico, usar el ejemplo por defecto (Qhapaq Ñan)
            logger.info("Ejemplo detectado: Por defecto (Qhapaq Ñan)")
            return SEO_ADAPTATION_RESPONSE

    # Buscar palabras clave en el mensaje
    for keyword, response in KEYWORD_RESPONSES.items():
        if keyword in message_lower:
            logger.debug(f"Palabra clave encontrada: '{keyword}'")
            return response

    # Si no hay coincidencia, retornar respuesta por defecto
    logger.debug("No se encontró palabra clave, usando respuesta por defecto")
    return DEFAULT_RESPONSE


def process_chat_message(data: dict) -> tuple:
    """
    Procesa el mensaje del chatbot y retorna la respuesta
    
    Args:
        data: Diccionario con los datos de la petición
        
    Returns:
        Tupla (response_dict, status_code)
    """
    try:
        # Obtener mensaje
        message = data.get('message')
        
        # Validar mensaje
        is_valid, error_message = validate_message(message)
        if not is_valid:
            logger.warning(f"Mensaje inválido: {error_message}")
            return {
                'success': False,
                'error': error_message,
                'timestamp': datetime.now().isoformat()
            }, 400
        
        # Log de la petición
        logger.info(f"✉️  Mensaje recibido: '{message[:100]}...'")
        
        # Generar respuesta
        response_text = generate_response(message)
        
        # Log de la respuesta
        logger.info(f"✅ Respuesta generada exitosamente")
        
        # Retornar respuesta exitosa
        return {
            'success': True,
            'response': response_text,
            'timestamp': datetime.now().isoformat()
        }, 200
        
    except Exception as e:
        logger.error(f"❌ Error procesando mensaje: {str(e)}")
        return {
            'success': False,
            'error': f'Error interno del servidor: {str(e)}',
            'timestamp': datetime.now().isoformat()
        }, 500
