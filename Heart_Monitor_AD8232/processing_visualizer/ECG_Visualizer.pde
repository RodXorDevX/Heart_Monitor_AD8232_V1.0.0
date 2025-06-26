import processing.serial.*;

Serial myPort;
String[] ports;
String portName = "";
boolean portSelected = false;
int val;
int[] values;
int index = 0;
int graphWidth = 1600;
int graphHeight = 400;
int margin = 50;
int yMin = 0;
int yMax = 1023;

// Botones
int btnW = 100, btnH = 30;
int btnX1 = 100, btnY1 = 10; // +1s
int btnX2 = 210, btnY2 = 10; // -1s
int btnX3 = 320, btnY3 = 10; // Zoom Y+
int btnX4 = 430, btnY4 = 10; // Zoom Y-

// Variables para BPM
float[] bpmValues = new float[200];
int bpmIndex = 0;
float currentBPM = 0;
int beatCount = 0;
int threshold = 500;
int errorCount = 0;
float lastBeatTime = 0;
float lastPeakValue = 0;

void setup() {
  size(1700, 500);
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
  // Dibujar gráfico de BPM
  drawBPMGraph();
  // Mostrar información
  drawInfo();
  // Dibujar botones
  drawButtons();
}

void drawButtons() {
  fill(200);
  rect(btnX1, btnY1, btnW, btnH); fill(0); textSize(16); textAlign(CENTER, CENTER); text("+1s", btnX1+btnW/2, btnY1+btnH/2);
  fill(200);
  rect(btnX2, btnY2, btnW, btnH); fill(0); text("-1s", btnX2+btnW/2, btnY2+btnH/2);
  fill(200);
  rect(btnX3, btnY3, btnW, btnH); fill(0); text("Zoom Y+", btnX3+btnW/2, btnY3+btnH/2);
  fill(200);
  rect(btnX4, btnY4, btnW, btnH); fill(0); text("Zoom Y-", btnX4+btnW/2, btnY4+btnH/2);
}

void mousePressed() {
  if (!portSelected) {
    for (int i = 0; i < ports.length; i++) {
      if (mouseY > 100 + i * 30 && mouseY < 100 + (i + 1) * 30) {
        portName = ports[i];
        myPort = new Serial(this, portName, 115200);
        myPort.bufferUntil('\n');
        portSelected = true;
        println("Puerto seleccionado: " + portName);
        values = new int[graphWidth];
        for (int j = 0; j < values.length; j++) {
          values[j] = 0;
        }
        index = 0;
        background(0);
      }
    }
  } else {
    // Botón +1s
    if (mouseX > btnX1 && mouseX < btnX1+btnW && mouseY > btnY1 && mouseY < btnY1+btnH) {
      graphWidth += 160;
      values = new int[graphWidth];
      index = 0;
      background(0);
    }
    // Botón -1s
    if (mouseX > btnX2 && mouseX < btnX2+btnW && mouseY > btnY2 && mouseY < btnY2+btnH && graphWidth > 320) {
      graphWidth -= 160;
      values = new int[graphWidth];
      index = 0;
      background(0);
    }
    // Zoom Y+
    if (mouseX > btnX3 && mouseX < btnX3+btnW && mouseY > btnY3 && mouseY < btnY3+btnH && yMax-yMin > 100) {
      yMin += 50;
      yMax -= 50;
    }
    // Zoom Y-
    if (mouseX > btnX4 && mouseX < btnX4+btnW && mouseY > btnY4 && mouseY < btnY4+btnH) {
      yMin = max(0, yMin-50);
      yMax = min(1023, yMax+50);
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
          // Detección de latido (umbral)
          float now = millis()/1000.0;
          if (val > threshold && lastPeakValue <= threshold && now - lastBeatTime > 0.2) {
            float interval = now - lastBeatTime;
            if (interval > 0) {
              currentBPM = 60.0 / interval;
              if (currentBPM >= 40 && currentBPM <= 200) {
                bpmValues[bpmIndex] = currentBPM;
                bpmIndex = (bpmIndex + 1) % bpmValues.length;
                beatCount++;
              }
            }
            lastBeatTime = now;
          }
          lastPeakValue = val;
          index = (index + 1) % graphWidth;
        } catch (NumberFormatException e) {
          errorCount++;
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
  // Líneas verticales (tiempo)
  int nDivs = 10;
  for (int i = 0; i <= nDivs; i++) {
    float x = margin + (i * graphWidth / nDivs);
    line(x, margin, x, margin + graphHeight);
    fill(150);
    textSize(12);
    textAlign(CENTER, TOP);
    text(nf(i*(graphWidth/160), 0, 0) + " ms", x, margin + graphHeight + 2);
  }
  // Líneas horizontales (amplitud)
  for (int i = 0; i <= 8; i++) {
    float y = margin + (i * graphHeight / 8);
    line(margin, y, margin + graphWidth, y);
    fill(150);
    textAlign(RIGHT, CENTER);
    textSize(12);
    int amp = int(map(8-i, 0, 8, yMin, yMax));
    text(amp, margin-5, y);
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
    float y = margin + graphHeight - map(values[arrayIndex], yMin, yMax, 0, graphHeight);
    vertex(x, y);
  }
  endShape();
}

void drawBPMGraph() {
  int bpmGraphHeight = 80;
  int bpmGraphY = margin + graphHeight + 40;
  fill(30);
  rect(margin, bpmGraphY, graphWidth, bpmGraphHeight);
  stroke(255,0,0);
  noFill();
  beginShape();
  for (int i = 0; i < bpmValues.length; i++) {
    float x = margin + map(i, 0, bpmValues.length-1, 0, graphWidth);
    float y = bpmGraphY + bpmGraphHeight - map(bpmValues[(bpmIndex + i) % bpmValues.length], 40, 200, 0, bpmGraphHeight);
    vertex(x, y);
  }
  endShape();
  // Ejes y etiquetas
  stroke(100);
  line(margin, bpmGraphY, margin, bpmGraphY + bpmGraphHeight);
  line(margin, bpmGraphY + bpmGraphHeight, margin + graphWidth, bpmGraphY + bpmGraphHeight);
  fill(255);
  textSize(12);
  textAlign(LEFT, BOTTOM);
  text("BPM", margin, bpmGraphY - 2);
  textAlign(RIGHT, BOTTOM);
  text("200", margin - 5, bpmGraphY + 5);
  textAlign(RIGHT, TOP);
  text("40", margin - 5, bpmGraphY + bpmGraphHeight - 5);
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
  text("Escala: " + yMin + "-" + yMax, margin + graphWidth - 100, margin + graphHeight + 20);
  // Información extra
  textSize(14);
  textAlign(LEFT, TOP);
  text("BPM Actual: " + nf(currentBPM, 0, 1), margin, margin + graphHeight + 130);
  text("Latidos: " + beatCount, margin + 200, margin + graphHeight + 130);
  text("Umbral: " + threshold, margin + 350, margin + graphHeight + 130);
  text("Errores: " + errorCount, margin + 500, margin + graphHeight + 130);
  // Instrucciones
  textSize(12);
  text("Puerto: " + portName, margin, margin + graphHeight + 40);
  text("Presiona 'r' para reiniciar", margin, margin + graphHeight + 55);
} 
