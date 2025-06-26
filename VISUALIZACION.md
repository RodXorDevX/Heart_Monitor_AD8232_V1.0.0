# 📊 Guía de Visualización de Señal ECG

Esta guía explica cómo visualizar la señal ECG del sensor AD8232 en tiempo real utilizando las herramientas proporcionadas en el proyecto.

## 🎯 **Opciones de Visualización**

### **1. Visualizador Python (Recomendado)**

Es la opción principal y más avanzada. Ofrece el mejor rendimiento y la mayor cantidad de características.

**Ventajas:**
- ✅ **Alto rendimiento:** Graficación optimizada para baja latencia y mínima demora.
- ✅ **Reconexión automática:** Si el ESP32 se desconecta, el visualizador intentará reconectarse.
- ✅ **Interfaz interactiva:** Botones para controlar el zoom y la ventana de tiempo.
- ✅ **Controles por teclado:** Ajusta el umbral de BPM, reinicia la vista y más.
- ✅ **Tema oscuro:** Interfaz optimizada para reducir la fatiga visual.

**Instalación y Uso:**
1.  Navega al directorio `python_visualizer`.
2.  Instala las dependencias: `pip install -r requirements.txt`
3.  Ejecuta el script: `python ecg_plotter.py`
4.  Se abrirá una ventana para que selecciones el puerto COM al que está conectado tu ESP32.

**Controles:**
- **Botones:**
  - `+1s` / `-1s`: Aumenta o disminuye la ventana de tiempo visible.
  - `Zoom+` / `Zoom-`: Acerca o aleja la vista en el eje de amplitud (Y).
- **Teclado:**
  - `r`: Reinicia los datos y los contadores.
  - `t` / `y`: Aumenta o disminuye el umbral para la detección de latidos.
  - `c`: Limpia el buffer de entrada del puerto serial.

### **2. Processing (Alternativa)**

Una opción más simple, útil para una visualización rápida o si Python no está disponible.

**Ventajas:**
- ✅ Fácil de configurar y usar.
- ✅ Buena calidad gráfica para visualización básica.

**Uso:**
1.  Abre el sketch `processing_visualizer/ECG_Visualizer.pde` con el IDE de Processing.
2.  Ejecuta el sketch.
3.  Haz clic sobre el nombre del puerto COM correspondiente a tu ESP32 en la lista que aparece.

### **3. Monitor Serial (Solo para Debugging)**

La forma más básica de ver los datos. Útil para verificar que el ESP32 está enviando información.

**Uso:**
1.  Conecta el ESP32 y abre un monitor serial (como el de Arduino IDE o PlatformIO).
2.  Configura la velocidad a **115200 baudios**.
3.  Verás los datos `ECG: [valor]` y los mensajes de BPM.

## 📈 **Interpretación de los Gráficos**

- **Gráfico Superior (Verde):** Muestra la señal ECG en tiempo real. Aquí es donde observarás las ondas P, QRS y T.
- **Gráfico Inferior (Rojo):** Muestra la tendencia de los latidos por minuto (BPM) a lo largo del tiempo.
- **Texto de Información:**
  - `Estado`: Muestra si el visualizador está "Conectado" o "Desconectado".
  - `ECG`: El último valor leído del sensor.
  - `BPM`: El último cálculo de latidos por minuto.
  - `Latidos`: Un contador de los latidos detectados desde el último reinicio.

## 🛠️ **Solución de Problemas**

- **No se muestra gráfico o no hay datos:**
    1. Asegúrate de que el ESP32 esté conectado y que el puerto COM seleccionado sea el correcto.
    2. Verifica que la velocidad de baudios esté en **115200**.
- **El gráfico se congela:**
    1. El visualizador de Python intentará reconectarse automáticamente.
    2. Si no lo logra, desconecta y reconecta el ESP32. El visualizador debería encontrarlo.
    3. Asegúrate de que ningún otro programa (como el monitor serial de Arduino/PlatformIO) esté usando el mismo puerto COM.
- **Señal muy ruidosa:**
    1. Revisa la conexión de los tres electrodos, especialmente el de referencia (RL).
    2. Asegúrate de que los electrodos estén bien adheridos a la piel.
    3. Aléjate de fuentes de interferencia electromagnética (móviles, portátiles conectados a la corriente, etc.).

## 📊 **Comparación de Opciones**

| Característica        | Visualizador Python | Visualizador Processing | Monitor Serial |
|-----------------------|---------------------|-------------------------|----------------|
| **Rendimiento**       | ⭐⭐⭐⭐⭐            | ⭐⭐⭐                    | ⭐               |
| **Interactividad**    | ⭐⭐⭐⭐⭐            | ⭐⭐                      | ⭐               |
| **Facilidad de Uso**  | ⭐⭐⭐⭐             | ⭐⭐⭐⭐                  | ⭐⭐⭐⭐⭐         |
| **Análisis de Datos** | ⭐⭐⭐⭐             | ⭐⭐                      | ⭐               |
| **Recomendado para**  | **Uso principal**   | Alternativa rápida      | Debugging      |

## 📝 **Notas Importantes**

1.  **Siempre verificar el puerto COM** al iniciar el visualizador.
2.  **El sensor AD8232 requiere 3.3V**, que es el voltaje nativo del ESP32.
3.  **La calidad de la señal depende críticamente de la correcta colocación y adhesión de los electrodos.**
4.  **Este es un proyecto con fines educativos** y no debe ser utilizado como un dispositivo médico profesional. 