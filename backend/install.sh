#!/bin/bash

echo "========================================"
echo " Instalando dependencias..."
echo "========================================"
echo ""

# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate

# Actualizar pip
pip install --upgrade pip

# Instalar dependencias
pip install -r requirements.txt

echo ""
echo "✅ Instalación completada!"
echo ""
echo "Para iniciar el servidor ejecuta:"
echo "  ./start.sh"
echo ""
