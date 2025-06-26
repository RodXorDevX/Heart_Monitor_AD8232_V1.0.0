# Monitor de Frecuencia Cardíaca AD8232

Este proyecto implementa un monitor de frecuencia cardíaca usando el sensor AD8232 de SparkFun con un Arduino Uno.

## Características

- Lectura en tiempo real de señales ECG
- Detección automática de latidos cardíacos
- Cálculo de frecuencia cardíaca (BPM)
- Verificación de conexión de electrodos
- Salida de datos por comunicación serial
- Filtrado de valores para evitar falsos positivos

## Conexiones del Hardware

### Sensor AD8232 a Arduino Uno:

| Pin AD8232 | Pin Arduino | Descripción |
|------------|-------------|-------------|
| LO+        | D2          | Detección de desconexión de electrodo positivo |
| LO-        | D3          | Detección de desconexión de electrodo negativo |
| OUTPUT     | A0          | Señal analógica del ECG |
| 3.3V       | 3.3V        | Alimentación |
| GND        | GND         | Tierra común |

### Electrodos:
- **Electrodo RA (Right Arm)**: Conectar al terminal RA del sensor
- **Electrodo LA (Left Arm)**: Conectar al terminal LA del sensor  
- **Electrodo RL (Right Leg)**: Conectar al terminal RL del sensor (tierra)

## Instalación y Uso

1. **Conectar el hardware** según el diagrama de conexiones
2. **Compilar y subir** el código al Arduino Uno
3. **Abrir el Monitor Serial** en el IDE de Arduino (9600 baudios)
4. **Colocar los electrodos** en el pecho del usuario:
   - RA: Brazo derecho
   - LA: Brazo izquierdo
   - RL: Pierna derecha (tierra)
5. **Observar los datos** en el monitor serial

## Interpretación de Datos

### Salida Serial:
- `ECG: [valor]`: Valor analógico de la señal ECG (0-1023)
- `¡LATIDO DETECTADO! BPM: [valor]`: Detección de latido con frecuencia calculada
- `¡ADVERTENCIA! Los electrodos no están conectados correctamente.`: Error de conexión
- Estadísticas cada 10 segundos con conteo de latidos

### Parámetros Ajustables:
- `threshold = 500`: Umbral para detectar latidos (ajustar según la señal)
- `delay(10)`: Frecuencia de muestreo (10ms entre lecturas)

## Consideraciones Importantes

1. **Calidad de la señal**: La calidad depende de la correcta colocación de los electrodos
2. **Movimiento**: Minimizar el movimiento para obtener lecturas estables
3. **Humedad**: Los electrodos deben estar bien adheridos a la piel
4. **Interferencias**: Mantener alejado de fuentes de interferencia eléctrica

## Limitaciones

- Detección básica de latidos (método de umbral)
- No reemplaza equipos médicos profesionales
- Para uso educativo y de desarrollo únicamente

## Solución de Problemas

### No se detectan latidos:
- Verificar conexiones de electrodos
- Ajustar el umbral (`threshold`)
- Asegurar buena adhesión de electrodos

### Señal muy débil:
- Verificar conexiones del sensor
- Comprobar alimentación de 3.3V
- Revisar colocación de electrodos

### Falsos positivos:
- Reducir el umbral
- Aumentar el delay mínimo entre detecciones
- Mejorar la estabilidad del usuario

## Licencia

Este proyecto es de código abierto y está disponible para uso educativo y de desarrollo. 