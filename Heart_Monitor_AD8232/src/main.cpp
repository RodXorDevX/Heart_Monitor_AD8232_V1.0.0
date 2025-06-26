#include <Arduino.h>

// Definición de pines para el sensor AD8232
const int LOplus = 25;    // GPIO para LO+
const int LOminus = 26;   // GPIO para LO-
const int output = 34;    // GPIO para la salida analógica del sensor (de preferencia 32, 33, 34, 35)

// Variables para el procesamiento de datos
int sensorValue = 0;
int filteredValue = 0;
bool leadsOff = false;
unsigned long lastBeatTime = 0;
unsigned long beatInterval = 0;
int bpm = 0;
int beatCount = 0;
const int threshold = 500;  // Umbral para detectar latidos
const unsigned long timeout = 2000; // Timeout para detectar latidos (2 segundos)

// Variable para control de tiempo de muestreo
const unsigned long sampleInterval = 4000; // Intervalo de muestreo en microsegundos (4ms -> 250Hz)
unsigned long lastSampleTime = 0; // Último tiempo de muestreo

// Variables para el filtro pasa bajos
const int filterSize = 10;  // Tamaño del filtro (ajustar según necesidad)
int filterBuffer[filterSize];
int filterIndex = 0;
int filterSum = 0;

// Variables para el filtro de mediana móvil (elimina picos de ruido)
const int medianSize = 5;
int medianBuffer[medianSize];
int medianIndex = 0;

// Definición del pin del LED interno para ESP32
const int ledPin = 2; // GPIO 2 es el LED interno en la mayoría de los ESP32
unsigned long previousBlinkMillis = 0;
const unsigned long blinkInterval = 1000; // Intervalo de parpadeo en ms
bool ledState = LOW;

void setup() {
  
  // Configuración de pines
  pinMode(LOplus, INPUT);
  pinMode(LOminus, INPUT);
  pinMode(output, INPUT);
  pinMode(ledPin, OUTPUT);
  
  // Inicializar buffers de filtro
  for (int i = 0; i < filterSize; i++) {
    filterBuffer[i] = 0;
  }
  for (int i = 0; i < medianSize; i++) {
    medianBuffer[i] = 0;
  }
  
  // Inicialización de comunicación serial
  Serial.begin(115200);
  Serial.println("Iniciando monitor de frecuencia cardíaca AD8232...");
  Serial.println("Esperando conexión de electrodos...");
}

// Función para calcular la mediana de un array
int calculateMedian(int arr[], int size) {
  int temp[size];
  // Copiar array para no modificar el original
  for (int i = 0; i < size; i++) {
    temp[i] = arr[i];
  }
  
  // Ordenar array
  for (int i = 0; i < size - 1; i++) {
    for (int j = i + 1; j < size; j++) {
      if (temp[i] > temp[j]) {
        int swap = temp[i];
        temp[i] = temp[j];
        temp[j] = swap;
      }
    }
  }
  
  // Retornar valor medio
  return temp[size / 2];
}

// Función para aplicar filtro pasa bajos
int applyLowPassFilter(int newValue) {
  // Restar el valor más antiguo
  filterSum -= filterBuffer[filterIndex];
  
  // Agregar el nuevo valor
  filterBuffer[filterIndex] = newValue;
  filterSum += newValue;
  
  // Mover índice
  filterIndex = (filterIndex + 1) % filterSize;
  
  // Retornar promedio
  return filterSum / filterSize;
}

// Función para aplicar filtro de mediana móvil
int applyMedianFilter(int newValue) {
  // Agregar nuevo valor al buffer
  medianBuffer[medianIndex] = newValue;
  medianIndex = (medianIndex + 1) % medianSize;
  
  // Retornar mediana
  return calculateMedian(medianBuffer, medianSize);
}

void loop() {
  // --- Blink no bloqueante usando millis() ---
  unsigned long currentMillis = millis();
  if (currentMillis - previousBlinkMillis >= blinkInterval) {
    previousBlinkMillis = currentMillis;
    ledState = !ledState;
    digitalWrite(ledPin, ledState);
  }

  // Control de tiempo de muestreo
  if (micros() - lastSampleTime < sampleInterval) {
    return; // No es tiempo de tomar una nueva muestra
  }
  lastSampleTime = micros();

  // Verificar si los electrodos están conectados correctamente
  if ((digitalRead(LOplus) == 1) || (digitalRead(LOminus) == 1)) {
    // Los electrodos no están conectados o hay mala conexión
    if (!leadsOff) {
      Serial.println("¡ADVERTENCIA! Los electrodos no están conectados correctamente.");
      leadsOff = true;
    }
    // No leer datos si los electrodos no están conectados
    return;
  } else {
    leadsOff = false;
  }
  
  // Leer el valor analógico del sensor
  int rawValue = analogRead(output);
  sensorValue = map(rawValue, 0, 4095, 0, 1023);
  
  // Aplicar filtros
  int medianFiltered = applyMedianFilter(sensorValue);
  filteredValue = applyLowPassFilter(medianFiltered);
  
  // Enviar datos por serial para visualización
  Serial.print("ECG: ");
  Serial.println(filteredValue);
  
  // Detección simple de latidos (método de umbral)
  if (filteredValue > threshold) {
    unsigned long currentTime = millis();
    
    // Evitar detecciones múltiples del mismo latido
    if (currentTime - lastBeatTime > 200) {  // Mínimo 200ms entre latidos
      beatCount++;
      beatInterval = currentTime - lastBeatTime;
      lastBeatTime = currentTime;
      
      // Calcular BPM
      if (beatInterval > 0) {
        bpm = 60000 / beatInterval;  // Convertir a latidos por minuto
        
        // Filtrar valores razonables de BPM (entre 40 y 200)
        if (bpm >= 40 && bpm <= 200) {
          Serial.print("¡LATIDO DETECTADO! BPM: ");
          Serial.println(bpm);
        }
      }
    }
  }
  
  // Mostrar estadísticas cada 10 segundos
  static unsigned long lastStatsTime = 0;
  if (millis() - lastStatsTime > 10000) {
    Serial.print("Latidos detectados en los últimos 10 segundos: ");
    Serial.println(beatCount);
    Serial.print("Último BPM calculado: ");
    Serial.println(bpm);
    Serial.println("---");
    
    // Reiniciar contador
    beatCount = 0;
    lastStatsTime = millis();
  }
}