@echo off
echo ========================================
echo  Backend GreenRank - Chatbot Server
echo ========================================
echo.

REM Activar entorno virtual
call venv\Scripts\activate.bat

REM Iniciar servidor
python app.py

pause
