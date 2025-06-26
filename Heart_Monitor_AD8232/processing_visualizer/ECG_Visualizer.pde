import processing.serial.*;

Serial myPort;
String[] ports;
String portName = "";
boolean portSelected = false;
int val;
int[] values;
int index = 0;
int graphWidth = 800;
int graphHeight = 400;
int margin = 50;

void setup() {
  size(900, 500);
  background(0);

  ports = Serial.list();
  textAlign(LEFT, TOP);
  textSize(18);
  fill(255);
  text("Selecciona el puerto COM haciendo clic sobre él:", 50, 50);
  for (int i = 0; i < ports.length; i++) {
    text(i + ": " + ports[i], 50, 100 + i * 30);
  }
}

void draw() {
  if (!portSelected) return;
  // Limpiar área del gráfico
  fill(0);
  noStroke();
  rect(margin, margin, graphWidth, graphHeight);
  // Dibujar cuadrícula
  drawGrid();
  // Dibujar señal ECG
  drawECGSignal();
  // Mostrar información
  drawInfo();
}

void mousePressed() {
  if (!portSelected) {
    for (int i = 0; i < ports.length; i++) {
      if (mouseY > 100 + i * 30 && mouseY < 100 + (i + 1) * 30) {
        portName = ports[i];
        myPort = new Serial(this, portName, 9600);
        myPort.bufferUntil('\n');
        portSelected = true;
        println("Puerto seleccionado: " + portName);
        // Inicializar arrays
        values = new int[graphWidth];
        for (int j = 0; j < values.length; j++) {
          values[j] = 0;
        }
        index = 0;
        background(0);
      }
    }
  }
}

void serialEvent(Serial myPort) {
  if (!portSelected) return;
  String inString = myPort.readStringUntil('\n');
  if (inString != null) {
    inString = trim(inString);
    // Buscar valores ECG en el formato "ECG: [valor]"
    if (inString.startsWith("ECG:")) {
      String[] parts = inString.split(":");
      if (parts.length > 1) {
        try {
          val = int(trim(parts[1]));
          // Agregar valor al array
          values[index] = val;
          index = (index + 1) % graphWidth;
        } catch (NumberFormatException e) {
          println("Error al parsear valor: " + inString);
        }
      }
    }
  }
}

void keyPressed() {
  if (portSelected && (key == 'r' || key == 'R')) {
    // Reiniciar valores
    for (int i = 0; i < values.length; i++) {
      values[i] = 0;
    }
    index = 0;
    background(0);
  }
}

void drawGrid() {
  stroke(50);
  strokeWeight(1);
  // Líneas verticales
  for (int i = 0; i <= 10; i++) {
    float x = margin + (i * graphWidth / 10);
    line(x, margin, x, margin + graphHeight);
  }
  // Líneas horizontales
  for (int i = 0; i <= 8; i++) {
    float y = margin + (i * graphHeight / 8);
    line(margin, y, margin + graphWidth, y);
  }
}

void drawECGSignal() {
  stroke(0, 255, 0); // Verde para la señal ECG
  strokeWeight(2);
  noFill();
  beginShape();
  for (int i = 0; i < graphWidth; i++) {
    int arrayIndex = (index + i) % graphWidth;
    float x = margin + i;
    float y = margin + graphHeight - map(values[arrayIndex], 0, 1023, 0, graphHeight);
    vertex(x, y);
  }
  endShape();
}

void drawInfo() {
  fill(255);
  noStroke();
  // Título
  textSize(20);
  text("Monitor de Frecuencia Cardíaca AD8232", margin, 10);
  // Valor actual
  textSize(16);
  text("Valor ECG: " + val, margin, margin + graphHeight + 20);
  // Escala
  text("Escala: 0-1023", margin + graphWidth - 100, margin + graphHeight + 20);
  // Instrucciones
  textSize(12);
  text("Puerto: " + portName, margin, margin + graphHeight + 40);
  text("Presiona 'r' para reiniciar", margin, margin + graphHeight + 55);
} 
