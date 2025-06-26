# 📊 Guía de Visualización de Señal ECG AD8232

Esta guía te muestra diferentes formas de visualizar la señal ECG del sensor AD8232 en tiempo real.

## 🎯 **Opciones de Visualización**

### **1. Processing (Recomendado para principiantes)**

**Ventajas:**
- ✅ Fácil de usar
- ✅ Gráfico en tiempo real suave
- ✅ Interfaz visual atractiva
- ✅ No requiere instalación compleja

**Instalación:**
1. Descargar Processing desde: https://processing.org/download
2. Instalar la librería "Serial" desde Sketch → Import Library → Add Library
3. Abrir el archivo `processing_visualizer/ECG_Visualizer.pde`
4. Cambiar `COM3` por tu puerto Arduino
5. Ejecutar el sketch

**Características:**
- Gráfico osciloscopio en tiempo real
- Cuadrícula de referencia
- Información de valores actuales
- Tecla 'r' para reiniciar

### **2. Python con Matplotlib (Avanzado)**

**Ventajas:**
- ✅ Análisis avanzado de datos
- ✅ Múltiples gráficos simultáneos
- ✅ Guardado de datos
- ✅ Personalización completa

**Instalación:**
```bash
# Opción 1: Script automático (Windows)
cd python_visualizer
install_and_run.bat

# Opción 2: Manual
pip install pyserial matplotlib numpy
python ecg_plotter.py
```

**Características:**
- Gráfico ECG en tiempo real
- Gráfico de frecuencia cardíaca (BPM)
- Controles de teclado:
  - `r` - Reiniciar datos
  - `t` - Aumentar umbral
  - `y` - Reducir umbral
  - `q` - Salir

### **3. Monitor Serial del Arduino IDE**

**Ventajas:**
- ✅ No requiere software adicional
- ✅ Fácil de usar
- ✅ Ideal para debugging

**Uso:**
1. Abrir Arduino IDE
2. Ir a Herramientas → Monitor Serial
3. Configurar velocidad a 9600 baudios
4. Ver datos en formato texto

## 🔧 **Configuración del Puerto Serial**

### **Encontrar tu puerto COM:**

**Windows:**
1. Abrir Administrador de dispositivos
2. Buscar en "Puertos (COM y LPT)"
3. El Arduino aparecerá como "Arduino Uno (COM3)" o similar

**Cambiar puerto en el código:**
```cpp
// En Processing
myPort = new Serial(this, "COM3", 9600); // Cambiar COM3

// En Python
visualizer = ECGVisualizer(port='COM3')  // Cambiar COM3
```

## 📈 **Interpretación de los Gráficos**

### **Señal ECG Normal:**
```
    /\    /\    /\    /\
   /  \  /  \  /  \  /  \
  /    \/    \/    \/    \
 /                        \
```

### **Elementos a observar:**
- **Onda P**: Depolarización auricular
- **Complejo QRS**: Depolarización ventricular
- **Onda T**: Repolarización ventricular
- **Frecuencia**: Normal 60-100 BPM en reposo

### **Problemas comunes:**
- **Señal plana**: Electrodos mal conectados
- **Ruido excesivo**: Interferencias eléctricas
- **Señal débil**: Electrodos mal adheridos

## 🛠️ **Solución de Problemas**

### **No se muestra gráfico:**
1. Verificar puerto COM correcto
2. Asegurar que Arduino esté conectado
3. Comprobar velocidad de baudios (9600)
4. Verificar que el código esté subido al Arduino

### **Gráfico sin datos:**
1. Verificar conexiones del sensor AD8232
2. Comprobar colocación de electrodos
3. Asegurar que los electrodos estén bien adheridos
4. Verificar alimentación de 3.3V

### **Señal muy ruidosa:**
1. Mantener alejado de fuentes de interferencia
2. Usar cables cortos
3. Asegurar buena tierra común
4. Minimizar movimiento del usuario

## 📊 **Comparación de Opciones**

| Característica | Processing | Python | Monitor Serial |
|----------------|------------|--------|----------------|
| Facilidad de uso | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Calidad gráfica | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ |
| Análisis avanzado | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ |
| Instalación | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| Personalización | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ |

## 🎯 **Recomendación**

- **Para principiantes**: Usar Processing
- **Para análisis avanzado**: Usar Python
- **Para debugging rápido**: Usar Monitor Serial

## 📝 **Notas Importantes**

1. **Siempre verificar el puerto COM** antes de ejecutar
2. **El sensor requiere 3.3V**, no 5V
3. **Los electrodos deben estar bien adheridos** para buena señal
4. **Minimizar movimiento** durante las mediciones
5. **Este es un proyecto educativo**, no reemplaza equipos médicos profesionales 