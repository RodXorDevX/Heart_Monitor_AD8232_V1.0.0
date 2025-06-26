import serial
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque
import numpy as np
import threading
import time
import tkinter as tk
from tkinter import simpledialog, ttk, messagebox
import serial.tools.list_ports
from matplotlib.widgets import Button

class ECGVisualizer:
    def __init__(self, port='COM8', baudrate=115200, max_points=2000):
        self.port = port
        self.baudrate = baudrate
        self.max_points = max_points
        
        # Datos para el gráfico
        self.ecg_data = deque(maxlen=max_points)
        self.time_data = deque(maxlen=max_points)
        self.bpm_data = deque(maxlen=50)
        
        # Configurar figura
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(12, 8))
        self.fig.suptitle('Monitor de Frecuencia Cardíaca AD8232', fontsize=16)
        
        # Configurar gráfico ECG
        self.ax1.set_title('Señal ECG en Tiempo Real')
        self.ax1.set_ylabel('Amplitud (0-1023)')
        self.ax1.set_xlabel('Tiempo (s)')
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_ylim(0, 1023)
        
        # Configurar gráfico BPM
        self.ax2.set_title('Frecuencia Cardíaca (BPM)')
        self.ax2.set_ylabel('BPM')
        self.ax2.set_xlabel('Tiempo (s)')
        self.ax2.grid(True, alpha=0.3)
        self.ax2.set_ylim(40, 200)
        
        # Líneas de gráfico
        self.line_ecg, = self.ax1.plot([], [], 'g-', linewidth=1.5, label='ECG')
        self.line_bpm, = self.ax2.plot([], [], 'r-', linewidth=2, label='BPM')
        
        # Texto para información
        self.text_info = self.ax1.text(0.02, 0.98, '', transform=self.ax1.transAxes, 
                                      verticalalignment='top', fontsize=10,
                                      bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        # Variables de control
        self.start_time = time.time()
        self.current_bpm = 0
        self.beat_count = 0
        self.last_beat_time = 0
        self.threshold = 500
        
        # Variables para manejo de errores
        self.error_count = 0
        self.last_valid_data = 0
        
        # Configurar comunicación serial
        try:
            self.ser = serial.Serial(port, baudrate, timeout=1)
            print(f"Conectado al puerto {port}")
            # Limpiar buffer de entrada
            self.ser.reset_input_buffer()
        except serial.SerialException as e:
            print(f"Error al conectar al puerto {port}: {e}")
            self.ser = None
        
        self.last_data_time = time.time()
        self.time_window = 10  # segundos visibles en el eje X
        self.y_min = 0
        self.y_max = 1023
    
    def read_serial_data(self):
        """Lee datos del puerto serial en un hilo separado"""
        if not self.ser:
            return
            
        while True:
            try:
                if self.ser.in_waiting:
                    # Leer línea y manejar errores de codificación
                    try:
                        line = self.ser.readline().decode('utf-8', errors='ignore').strip()
                        if line:  # Solo procesar líneas no vacías
                            self.process_data(line)
                            self.last_data_time = time.time()
                    except UnicodeDecodeError as e:
                        # Si hay error de codificación, limpiar buffer y continuar
                        self.error_count += 1
                        if self.error_count % 10 == 0:  # Mostrar error cada 10 veces
                            print(f"Error de codificación (ignorado): {e}")
                        self.ser.reset_input_buffer()
                        continue
                        
                # Watchdog: si no llegan datos en 2 segundos, reinicia la conexión
                if time.time() - self.last_data_time > 2:
                    print("No llegan datos, reiniciando conexión serial...")
                    try:
                        self.ser.close()
                    except:
                        pass
                    try:
                        self.ser = serial.Serial(self.port, self.baudrate, timeout=1)
                        self.ser.reset_input_buffer()
                        print(f"Reconectado al puerto {self.port}")
                        self.last_data_time = time.time()
                    except Exception as e:
                        print(f"Error al reconectar: {e}")
                        time.sleep(1)
                time.sleep(0.001)
            except Exception as e:
                print(f"Error leyendo datos: {e}")
                time.sleep(0.1)  # Pequeña pausa antes de reintentar
                continue
    
    def process_data(self, line):
        """Procesa los datos recibidos del Arduino"""
        current_time = time.time() - self.start_time
        
        if line.startswith('ECG:'):
            try:
                value = int(line.split(':')[1])
                self.ecg_data.append(value)
                self.time_data.append(current_time)
                self.last_valid_data = value
                self.error_count = 0  # Resetear contador de errores
                
                # Detección de latidos
                if value > self.threshold and (current_time - self.last_beat_time) > 0.2:
                    self.beat_count += 1
                    if self.last_beat_time > 0:
                        interval = current_time - self.last_beat_time
                        bpm = 60 / interval
                        if 40 <= bpm <= 200:
                            self.bpm_data.append(bpm)
                            self.current_bpm = bpm
                    self.last_beat_time = current_time
                    
            except (ValueError, IndexError) as e:
                # Si hay error al parsear, usar el último valor válido
                if self.last_valid_data > 0:
                    self.ecg_data.append(self.last_valid_data)
                    self.time_data.append(current_time)
                self.error_count += 1
    
    def update_plot(self, frame):
        """Actualiza el gráfico"""
        if len(self.ecg_data) > 1:
            # Actualizar gráfico ECG
            self.line_ecg.set_data(list(self.time_data), list(self.ecg_data))
            tmax = self.time_data[-1]
            tmin = max(0, tmax - self.time_window)
            self.ax1.set_xlim(tmin, tmax)
            self.ax1.set_ylim(self.y_min, self.y_max)
            
            # Actualizar gráfico BPM
            if len(self.bpm_data) > 1:
                bpm_times = list(self.time_data)[-len(self.bpm_data):]
                self.line_bpm.set_data(bpm_times, list(self.bpm_data))
                self.ax2.set_xlim(tmin, tmax)
            
            # Actualizar información
            info_text = f'BPM Actual: {self.current_bpm:.1f}\nLatidos: {self.beat_count}\nUmbral: {self.threshold}\nErrores: {self.error_count}'
            self.text_info.set_text(info_text)
        
        return self.line_ecg, self.line_bpm, self.text_info
    
    def on_key_press(self, event):
        """Maneja eventos de teclado"""
        if event.key == 'r':
            # Reiniciar datos
            self.ecg_data.clear()
            self.time_data.clear()
            self.bpm_data.clear()
            self.beat_count = 0
            self.start_time = time.time()
            self.error_count = 0
            print("Datos reiniciados")
        elif event.key == 't':
            # Aumentar umbral
            self.threshold = max(100, min(900, self.threshold + 50))
            print(f"Umbral ajustado a: {self.threshold}")
        elif event.key == 'y':
            # Reducir umbral
            self.threshold = max(100, min(900, self.threshold - 50))
            print(f"Umbral ajustado a: {self.threshold}")
        elif event.key == 'c':
            # Limpiar buffer serial
            if self.ser:
                self.ser.reset_input_buffer()
                print("Buffer serial limpiado")
    
    def add_buttons(self):
        axcolor = 'lightgoldenrodyellow'
        ax_time_plus = plt.axes([0.8, 0.92, 0.05, 0.05])
        ax_time_minus = plt.axes([0.74, 0.92, 0.05, 0.05])
        ax_yplus = plt.axes([0.68, 0.92, 0.05, 0.05])
        ax_yminus = plt.axes([0.62, 0.92, 0.05, 0.05])
        b_time_plus = Button(ax_time_plus, '+1s', color=axcolor, hovercolor='0.975')
        b_time_minus = Button(ax_time_minus, '-1s', color=axcolor, hovercolor='0.975')
        b_yplus = Button(ax_yplus, 'Zoom Y+', color=axcolor, hovercolor='0.975')
        b_yminus = Button(ax_yminus, 'Zoom Y-', color=axcolor, hovercolor='0.975')
        b_time_plus.on_clicked(self.increase_time_window)
        b_time_minus.on_clicked(self.decrease_time_window)
        b_yplus.on_clicked(self.zoom_in_y)
        b_yminus.on_clicked(self.zoom_out_y)

    def increase_time_window(self, event):
        self.time_window += 1
    def decrease_time_window(self, event):
        if self.time_window > 1:
            self.time_window -= 1
    def zoom_in_y(self, event):
        # Zoom in: reducir el rango Y
        center = (self.y_max + self.y_min) / 2
        span = (self.y_max - self.y_min) / 2
        if span > 50:
            self.y_min += span * 0.1
            self.y_max -= span * 0.1
    def zoom_out_y(self, event):
        # Zoom out: aumentar el rango Y
        center = (self.y_max + self.y_min) / 2
        span = (self.y_max - self.y_min) / 2
        self.y_min = max(0, self.y_min - span * 0.1)
        self.y_max = min(1023, self.y_max + span * 0.1)

    def start(self):
        """Inicia la visualización"""
        if not self.ser:
            print("No se pudo conectar al puerto serial")
            return
        
        # Iniciar hilo para lectura de datos
        serial_thread = threading.Thread(target=self.read_serial_data, daemon=True)
        serial_thread.start()
        
        # Configurar evento de teclado
        self.fig.canvas.mpl_connect('key_press_event', self.on_key_press)
        
        # Iniciar animación con parámetros mejorados
        self.add_buttons()
        ani = animation.FuncAnimation(self.fig, self.update_plot, interval=20, 
                                    blit=True, cache_frame_data=False)
        
        print("Visualización iniciada. Controles:")
        print("  'r' - Reiniciar datos")
        print("  't' - Aumentar umbral")
        print("  'y' - Reducir umbral")
        print("  'c' - Limpiar buffer serial")
        print("  'q' - Salir")
        
        plt.show()
    
    def close(self):
        """Cierra la conexión serial"""
        if self.ser:
            self.ser.close()

def seleccionar_puerto():
    ports = [port.device for port in serial.tools.list_ports.comports()]
    if not ports:
        print("No se encontraron puertos COM.")
        exit(1)
    root = tk.Tk()
    root.title("Seleccionar puerto COM")
    root.geometry("350x120")
    tk.Label(root, text="Selecciona el puerto COM:").pack(pady=10)
    combo = ttk.Combobox(root, values=ports, state="readonly")
    combo.pack()
    combo.current(0)
    seleccionado = []
    def confirmar():
        seleccionado.append(combo.get())
        root.destroy()
    tk.Button(root, text="Aceptar", command=confirmar).pack(pady=10)
    root.mainloop()
    if not seleccionado:
        messagebox.showerror("Error", "No se seleccionó ningún puerto.")
        exit(1)
    return seleccionado[0]

if __name__ == "__main__":
    puerto = seleccionar_puerto()
    visualizer = ECGVisualizer(port=puerto)
    try:
        visualizer.start()
    except KeyboardInterrupt:
        print("\nCerrando visualización...")
    finally:
        visualizer.close() 