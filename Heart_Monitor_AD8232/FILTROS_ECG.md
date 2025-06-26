# 🔧 Guía de Filtros para Señal ECG AD8232

Esta guía explica los filtros implementados para mejorar la calidad de la señal ECG del sensor AD8232.

## 📊 **Problema: Ruido en la Señal ECG**

La señal del sensor AD8232 puede contener varios tipos de ruido:
- **Ruido de línea de 50/60 Hz** (interferencia eléctrica)
- **Ruido de movimiento** (artefactos musculares)
- **Ruido de contacto** (mala adhesión de electrodos)
- **Ruido de alta frecuencia** (interferencias electromagnéticas)

## 🛠️ **Filtros Implementados**

### **1. Filtro de Mediana Móvil (Arduino)**
```cpp
const int medianSize = 5;
int medianBuffer[medianSize];
```

**Función:** Elimina picos de ruido súbitos
- Toma 5 muestras consecutivas
- Calcula la mediana (valor del medio)
- Elimina valores atípicos

**Ventajas:**
- ✅ Elimina picos de ruido
- ✅ Preserva la forma de la señal
- ✅ Bajo costo computacional

### **2. Filtro Pasa Bajos (Arduino)**
```cpp
const int filterSize = 10;
int filterBuffer[filterSize];
```

**Función:** Suaviza la señal eliminando frecuencias altas
- Promedio móvil de 10 muestras
- Reduce ruido de alta frecuencia
- Suaviza la señal

**Ventajas:**
- ✅ Reduce ruido de alta frecuencia
- ✅ Señal más suave
- ✅ Fácil de implementar

### **3. Filtro de Promedio Móvil (Python)**
```python
self.filter_window = 5
self.filter_buffer = deque(maxlen=self.filter_window)
```

**Función:** Filtro adicional en el visualizador
- Promedio móvil configurable
- Se puede ajustar en tiempo real
- Complementa los filtros del Arduino

## ⚙️ **Parámetros Ajustables**

### **En Arduino (`src/main.cpp`):**
```cpp
const int filterSize = 10;     // Tamaño del filtro pasa bajos
const int medianSize = 5;      // Tamaño del filtro de mediana
const int threshold = 500;     // Umbral para detectar latidos
```

### **En Python (`ecg_plotter_advanced.py`):**
```python
self.filter_window = 5        // Tamaño del filtro adicional
self.threshold = 500          // Umbral para detección
```

## 🎛️ **Controles en Tiempo Real**

### **Teclas de Control:**
- **`t`** - Aumentar umbral (+50)
- **`y`** - Reducir umbral (-50)
- **`f`** - Cambiar tamaño del filtro (+2)
- **`r`** - Reiniciar datos

### **Ajustes Recomendados:**

**Para señal muy ruidosa:**
- Aumentar `filterSize` a 15-20
- Aumentar `medianSize` a 7
- Reducir `threshold` a 300-400

**Para señal muy suave (poca actividad):**
- Reducir `filterSize` a 5-8
- Reducir `medianSize` a 3
- Aumentar `threshold` a 600-700

## 📈 **Comparación de Filtros**

| Filtro | Elimina | Preserva | Costo |
|--------|---------|----------|-------|
| Mediana | Picos de ruido | Forma de señal | Bajo |
| Pasa Bajos | Frecuencias altas | Tendencias | Bajo |
| Promedio Móvil | Ruido general | Señal suave | Muy bajo |

## 🔍 **Diagnóstico de Problemas**

### **Señal muy ruidosa:**
1. Verificar conexiones de electrodos
2. Aumentar tamaño de filtros
3. Reducir umbral de detección
4. Mejorar adhesión de electrodos

### **Señal muy suave:**
1. Verificar alimentación del sensor (3.3V)
2. Reducir tamaño de filtros
3. Aumentar umbral de detección
4. Verificar colocación de electrodos

### **Sin detección de latidos:**
1. Ajustar umbral según la señal
2. Verificar que los electrodos estén conectados
3. Asegurar buena adhesión
4. Minimizar movimiento

## 🎯 **Optimización de Parámetros**

### **Paso 1: Observar la señal**
- Usar el visualizador avanzado
- Identificar el rango de valores
- Observar la frecuencia de latidos

### **Paso 2: Ajustar filtros**
- Empezar con valores por defecto
- Ajustar según la calidad de la señal
- Probar diferentes combinaciones

### **Paso 3: Optimizar detección**
- Ajustar umbral para detectar latidos
- Verificar que no haya falsos positivos
- Confirmar que no se pierdan latidos reales

## 📝 **Notas Importantes**

1. **Los filtros introducen retardo:** Cuanto más grandes, más retardo
2. **Filtros muy agresivos pueden eliminar la señal real**
3. **El umbral debe ajustarse según la persona y condiciones**
4. **Los electrodos son más importantes que los filtros**

## 🔬 **Filtros Avanzados (Opcional)**

Para usuarios avanzados, se puede implementar:
- **Filtro Butterworth** (requiere scipy)
- **Filtro de Kalman**
- **Filtro adaptativo**
- **Análisis espectral**

Estos filtros requieren más recursos computacionales pero pueden proporcionar mejor calidad de señal.

---

**Recuerda:** Los filtros mejoran la señal, pero la calidad de los electrodos y su colocación es fundamental para obtener buenos resultados. 