# Monitor de Frecuencia Cardíaca AD8232

Este proyecto implementa un monitor de frecuencia cardíaca usando el sensor AD8232 de SparkFun con Arduino Uno o ESP32, con visualización avanzada en Python y Processing.

## Características

- Lectura en tiempo real de señales ECG
- Detección automática de latidos cardíacos
- Cálculo y visualización de frecuencia cardíaca (BPM)
- Verificación de conexión de electrodos
- Salida de datos por comunicación serial
- Filtros digitales para mejorar la señal
- **Visualización avanzada en Python y Processing**
- **Selector visual de puerto COM**
- **Botones para ajustar ventana de tiempo y zoom en Y**
- **Gráfico de BPM y métricas en ambas interfaces**

## Conexiones del Hardware

### Sensor AD8232 a Arduino Uno/ESP32:

| Pin AD8232 | Pin Arduino/ESP32 | Descripción |
|------------|-------------------|-------------|
| LO+        | D2 / GPIO25       | Detección de desconexión de electrodo positivo |
| LO-        | D3 / GPIO26       | Detección de desconexión de electrodo negativo |
| OUTPUT     | A0 / GPIO34       | Señal analógica del ECG |
| 3.3V       | 3.3V              | Alimentación |
| GND        | GND               | Tierra común |

### Electrodos:
- **Electrodo RA (Right Arm)**: Conectar al terminal RA del sensor
- **Electrodo LA (Left Arm)**: Conectar al terminal LA del sensor  
- **Electrodo RL (Right Leg)**: Conectar al terminal RL del sensor (tierra)

## Instalación y Uso

### 1. **Conectar el hardware** según el diagrama de conexiones
### 2. **Compilar y subir** el código al Arduino Uno o ESP32
### 3. **Abrir el visualizador** (Python o Processing)

### **Visualizador Python**
- Ejecuta `python ecg_plotter.py`
- Selecciona el puerto COM en la ventana emergente
- Usa los **botones en la ventana** para:
  - `+1s` / `-1s`: Ajustar la ventana de tiempo (eje X)
  - `Zoom Y+` / `Zoom Y-`: Zoom in/out en el eje Y (amplitud)
- Observa:
  - Gráfico ECG (arriba)
  - Gráfico de BPM (abajo)
  - Información: BPM actual, latidos, umbral, errores

### **Visualizador Processing**
- Ejecuta el sketch `ECG_Visualizer.pde`
- Haz clic sobre el puerto COM que desees usar
- Usa los **botones en la ventana** para:
  - `+1s` / `-1s`: Ajustar la ventana de tiempo (cantidad de muestras)
  - `Zoom Y+` / `Zoom Y-`: Zoom in/out en el eje Y
- Observa:
  - Gráfico ECG
  - Gráfico de BPM
  - Información: BPM actual, latidos, umbral, errores

## Parámetros y recomendaciones óptimas

- **Velocidad serial:** 115200 baudios
- **Delay en microcontrolador:** 5 ms (`delay(5);`) para ~200 Hz de muestreo
- **Umbral de latido:** 500 (ajustable en el código o visualizador)
- **Ventana de tiempo:** Ajustable con botones (recomendado 5-10 segundos)
- **Zoom Y:** Ajustable con botones para ver detalles de la señal

## Interpretación de Datos

- `ECG: [valor]`: Valor analógico de la señal ECG (0-1023)
- `BPM Actual`: Frecuencia cardíaca calculada en tiempo real
- `Latidos`: Conteo de latidos detectados
- `Umbral`: Valor de umbral para detección de latido
- `Errores`: Conteo de errores de parsing/lectura

## Solución de Problemas

- **No se detectan latidos:** Ajusta el umbral, revisa conexiones y adhesión de electrodos
- **Señal ruidosa:** Ajusta filtros, mejora la colocación de electrodos
- **El gráfico se congela:** Cierra otros programas que usen el puerto serie, reduce la velocidad de muestreo
- **No aparece el puerto:** Verifica conexión USB y drivers

## Licencia

Este proyecto es de código abierto y está disponible para uso educativo y de desarrollo. 