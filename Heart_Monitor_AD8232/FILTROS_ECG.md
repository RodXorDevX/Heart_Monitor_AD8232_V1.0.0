# 🔧 Guía de Filtros para la Señal ECG

Esta guía explica los filtros implementados en el firmware del ESP32 para mejorar la calidad de la señal del sensor AD8232.

## 📊 **El Problema: Ruido en la Señal ECG**

La señal cruda de un sensor ECG es susceptible a varios tipos de ruido que pueden dificultar la detección de latidos:
- **Ruido de línea de 50/60 Hz:** Interferencia de la red eléctrica.
- **Ruido de movimiento:** Artefactos generados por la actividad muscular del usuario.
- **Ruido de contacto:** Causado por una mala adhesión de los electrodos.
- **Ruido de alta frecuencia:** Proveniente de otras fuentes electromagnéticas.

Para mitigar estos problemas, el código de `src/main.cpp` implementa dos filtros digitales en cascada.

## 🛠️ **Filtros Implementados en el ESP32**

La señal cruda del sensor pasa por estos dos filtros antes de ser enviada al visualizador:

### **1. Filtro de Mediana Móvil**
Este es el primer filtro que procesa la señal.

```cpp
// en src/main.cpp
const int medianSize = 5;
```

- **Función:** Suaviza la señal eliminando picos de ruido anómalos y súbitos (como los causados por un movimiento brusco) sin afectar significativamente la forma de la onda QRS.
- **Cómo funciona:** Toma un conjunto de las últimas 5 muestras, las ordena y selecciona el valor medio (la mediana). Este valor es mucho menos sensible a valores atípicos (picos) que un promedio simple.

### **2. Filtro Pasa Bajos (Promedio Móvil)**
La señal, ya procesada por el filtro de mediana, pasa a través de este segundo filtro.

```cpp
// en src/main.cpp
const int filterSize = 10;
```
- **Función:** Elimina el ruido de alta frecuencia restante y suaviza la señal general.
- **Cómo funciona:** Calcula el promedio de las últimas 10 muestras. Este proceso atenúa las variaciones rápidas (ruido de alta frecuencia) y deja pasar las variaciones más lentas (la señal ECG).

## 🎛️ **Ajuste de Parámetros**

Los parámetros de los filtros y de la detección de latidos se pueden ajustar directamente en el código `src/main.cpp` antes de subirlo al ESP32.

```cpp
const int medianSize = 5;      // Tamaño del filtro de mediana.
const int filterSize = 10;     // Tamaño del filtro pasa bajos (promedio móvil).
const int threshold = 500;     // Umbral para detectar un latido.
```

- **Ajuste del `threshold` (Umbral):** Este es el parámetro más importante para la detección de latidos.
  - **Si no se detectan latidos:** Puede que el umbral sea demasiado alto. Intenta reducirlo en pasos de 50.
  - **Si se detectan latidos falsos:** El umbral puede ser demasiado bajo. Auméntalo.
  - **Puedes ajustarlo en tiempo real** desde el visualizador Python con las teclas `t` (subir) y `y` (bajar).

## 📈 **Diagnóstico y Recomendaciones**

- **Si la señal es muy ruidosa incluso después de los filtros:**
    1.  **Revisa los electrodos:** Esta es la causa más común. Asegúrate de que estén bien adheridos y en la ubicación correcta. El electrodo de referencia (RL) es crucial.
    2.  **Aumenta los tamaños de los filtros:** Puedes probar con `medianSize = 7` o `filterSize = 15`. Ten en cuenta que esto introducirá un pequeño retardo adicional en la señal.
- **Si la señal se ve "demasiado" suave y se pierden los picos QRS:**
    1.  Reduce el tamaño de los filtros, especialmente `filterSize`. Puedes probar con `filterSize = 5`.

## 📝 **Notas Importantes**

1.  **Calidad sobre cantidad:** Una buena colocación de los electrodos es mucho más efectiva que cualquier filtro digital.
2.  **Retardo (Latencia):** Los filtros digitales siempre introducen un pequeño retardo. Los valores actuales están equilibrados para ofrecer un buen filtrado con una latencia mínima.
3.  **El `threshold` es subjetivo:** El valor óptimo puede variar entre diferentes personas y colocaciones de electrodos. La capacidad de ajustarlo en tiempo real es una de las mayores ventajas del visualizador de Python.

## 🔬 **Filtros Avanzados (Opcional)**

Para usuarios avanzados, se puede implementar:
- **Filtro Butterworth** (requiere scipy)
- **Filtro de Kalman**
- **Filtro adaptativo**
- **Análisis espectral**

Estos filtros requieren más recursos computacionales pero pueden proporcionar mejor calidad de señal.

---

**Recuerda:** Los filtros mejoran la señal, pero la calidad de los electrodos y su colocación es fundamental para obtener buenos resultados. 