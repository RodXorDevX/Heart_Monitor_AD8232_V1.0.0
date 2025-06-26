@echo off
echo ========================================
echo Instalador del Visualizador ECG AD8232
echo ========================================
echo.

echo Instalando dependencias de Python...
pip install -r requirements.txt

echo.
echo ========================================
echo Dependencias instaladas correctamente!
echo ========================================
echo.
echo Para ejecutar el visualizador:
echo 1. Asegurate de que el Arduino este conectado
echo 2. Verifica el puerto COM en ecg_plotter.py
echo 3. Ejecuta: python ecg_plotter.py
echo.
pause 