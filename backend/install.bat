@echo off
echo ========================================
echo  Instalando dependencias...
echo ========================================
echo.

REM Crear entorno virtual
python -m venv venv

REM Activar entorno virtual
call venv\Scripts\activate.bat

REM Actualizar pip
python -m pip install --upgrade pip

REM Instalar dependencias
pip install -r requirements.txt

echo.
echo ========================================
echo  Instalacion completada!
echo ========================================
echo.
echo Para iniciar el servidor ejecuta:
echo   start.bat
echo.

pause
