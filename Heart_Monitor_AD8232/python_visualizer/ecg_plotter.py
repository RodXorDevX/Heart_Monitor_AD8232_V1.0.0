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
    def __init__(self, port='COM8', baudrate=115200, max_points=800):  # Reducido a 800 puntos (4 segundos a 200Hz)
        self.port = port
        self.baudrate = baudrate
        self.max_points = max_points
        
        # Datos para el gráfico (similar a Processing)
        self.values = [0] * max_points
        self.index = 0
        self.current_value = 0
        self.bpm_values = [0] * 100  # Reducido para mejor rendimiento
        self.bpm_index = 0
        
        # Configurar figura
        plt.style.use('dark_background')
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(12, 8))
        self.fig.patch.set_facecolor('#000000')
        self.ax1.set_facecolor('#1C1C1C')
        self.ax2.set_facecolor('#1C1C1C')
        
        self.fig.suptitle('Monitor de Frecuencia Cardíaca AD8232', fontsize=16, color='white')
        
        # Configurar gráfico ECG
        self.ax1.set_title('Señal ECG en Tiempo Real', color='white')
        self.ax1.set_ylabel('Amplitud (0-1023)', color='white')
        self.ax1.set_xlabel('Tiempo (s)', color='white')
        self.ax1.tick_params(colors='white')
        self.ax1.grid(True, alpha=0.2)
        self.ax1.set_ylim(0, 1023)
        
        # Configurar gráfico BPM
        self.ax2.set_title('Frecuencia Cardíaca (BPM)', color='white')
        self.ax2.set_ylabel('BPM', color='white')
        self.ax2.set_xlabel('Tiempo (s)', color='white')
        self.ax2.tick_params(colors='white')
        self.ax2.grid(True, alpha=0.2)
        self.ax2.set_ylim(40, 200)
        
        # Líneas de gráfico
        self.line_ecg, = self.ax1.plot([], [], 'g-', linewidth=1)
        self.line_bpm, = self.ax2.plot([], [], 'r-', linewidth=1.5)
        
        # Texto para información
        self.text_info = self.ax1.text(0.02, 0.98, '', transform=self.ax1.transAxes,
                                      verticalalignment='top', fontsize=10,
                                      bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        # Variables de control
        self.current_bpm = 0
        self.beat_count = 0
        self.last_beat_time = 0
        self.threshold = 500
        self.last_peak_value = 0
        
        # Variables para control de tiempo
        self.last_update = time.time()
        self.update_interval = 0.001# 5ms entre actualizaciones
        
        # Configurar comunicación serial
        self.connect_serial()
        
        self.running = True
        self.reconnect_count = 0
        self.last_data_time = time.time()
        self.y_min = 0
        self.y_max = 1023
        
    def connect_serial(self):
        """Intenta conectar al puerto serial"""
        try:
            if hasattr(self, 'ser') and self.ser:
                self.ser.close()
            self.ser = serial.Serial(self.port, self.baudrate, timeout=0)
            self.ser.reset_input_buffer()
            print(f"Conectado al puerto {self.port}")
            return True
        except Exception as e:
            print(f"Error al conectar al puerto {self.port}: {e}")
            self.ser = None
            return False

    def read_serial_data(self):
        """Lee datos del puerto serial en un hilo separado"""
        reconnect_delay = 0.5# Tiempo entre intentos de reconexión
        last_reconnect = 0
        
        while self.running:
            try:
                # Verificar si necesitamos reconectar
                if (not self.ser or not self.ser.is_open) and time.time() - last_reconnect > reconnect_delay:
                    if self.connect_serial():
                        last_reconnect = time.time()
                    else:
                        time.sleep(0.001)
                        continue
                
                # Leer datos si hay disponibles
                if self.ser and self.ser.is_open and self.ser.in_waiting > 0:
                    data = self.ser.readline().decode('ascii', errors='ignore').strip()
                    if data.startswith('ECG:'):
                        try:
                            value = int(data.split(':')[1])
                            self.values[self.index] = value
                            self.current_value = value
                            
                            # Detección de latido
                            now = time.time()
                            if value > self.threshold and self.last_peak_value <= self.threshold and (now - self.last_beat_time) > 0.2:
                                interval = now - self.last_beat_time
                                if interval > 0:
                                    bpm = 60.0 / interval
                                    if 40 <= bpm <= 200:
                                        self.bpm_values[self.bpm_index] = bpm
                                        self.bpm_index = (self.bpm_index + 1) % len(self.bpm_values)
                                        self.current_bpm = bpm
                                        self.beat_count += 1
                                self.last_beat_time = now
                            self.last_peak_value = value
                            
                            self.index = (self.index + 1) % self.max_points
                            self.last_data_time = now
                            
                        except ValueError:
                            pass
                else:
                    # Pequeña pausa si no hay datos
                    time.sleep(0.001)
                    
            except Exception as e:
                print(f"Error en lectura serial: {e}")
                self.ser = None
                time.sleep(0.001)

    def update_plot(self, frame):
        """Actualiza el gráfico"""
        current_time = time.time()
        
        # Control de frecuencia de actualización
        if current_time - self.last_update < self.update_interval:
            return self.line_ecg, self.line_bpm, self.text_info
        
        self.last_update = current_time
        
        # Crear arrays para el gráfico
        x = np.arange(self.max_points)
        y = np.roll(self.values, -self.index)
        
        # Actualizar gráfico ECG
        self.line_ecg.set_data(x, y)
        self.ax1.set_xlim(0, self.max_points)
        self.ax1.set_ylim(self.y_min, self.y_max)
        
        # Actualizar gráfico BPM
        if self.current_bpm > 0:
            bpm_x = np.arange(len(self.bpm_values))
            bpm_y = np.roll(self.bpm_values, -self.bpm_index)
            self.line_bpm.set_data(bpm_x, bpm_y)
            self.ax2.set_xlim(0, len(self.bpm_values))
        
        # Actualizar información
        status = "Conectado" if (self.ser and self.ser.is_open) else "Desconectado"
        info_text = f'Estado: {status}\nECG: {self.current_value}\nBPM: {self.current_bpm:.0f}\nLatidos: {self.beat_count}'
        self.text_info.set_text(info_text)
        
        return self.line_ecg, self.line_bpm, self.text_info

    def on_key_press(self, event):
        """Maneja eventos de teclado"""
        if event.key == 'r':
            # Reiniciar datos
            self.values = [0] * self.max_points
            self.index = 0
            self.current_value = 0
            self.bpm_values = [0] * 100
            self.bpm_index = 0
            self.beat_count = 0
            self.last_beat_time = 0
            self.last_peak_value = 0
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
        # Configuración de botones con mejor visibilidad
        button_color = '#404040'
        text_color = 'white'
        hover_color = '#606060'
        
        # Crear ejes para los botones con más espacio
        ax_time_plus = plt.axes([0.82, 0.92, 0.06, 0.04])
        ax_time_minus = plt.axes([0.75, 0.92, 0.06, 0.04])
        ax_yplus = plt.axes([0.68, 0.92, 0.06, 0.04])
        ax_yminus = plt.axes([0.61, 0.92, 0.06, 0.04])
        
        # Crear botones con estilo mejorado
        button_props = dict(color=button_color, hovercolor=hover_color)
        self.b_time_plus = Button(ax_time_plus, '+1s', **button_props)
        self.b_time_minus = Button(ax_time_minus, '-1s', **button_props)
        self.b_yplus = Button(ax_yplus, 'Zoom+', **button_props)
        self.b_yminus = Button(ax_yminus, 'Zoom-', **button_props)
        
        # Ajustar color del texto
        for button in [self.b_time_plus, self.b_time_minus, self.b_yplus, self.b_yminus]:
            button.label.set_color(text_color)
        
        # Conectar eventos
        self.b_time_plus.on_clicked(self.increase_time_window)
        self.b_time_minus.on_clicked(self.decrease_time_window)
        self.b_yplus.on_clicked(self.zoom_in_y)
        self.b_yminus.on_clicked(self.zoom_out_y)

    def increase_time_window(self, event):
        self.max_points += 200
        self.values = [0] * self.max_points
        self.index = 0
        print(f"Ventana de tiempo aumentada a {self.max_points} puntos.")
        plt.draw()

    def decrease_time_window(self, event):
        if self.max_points > 400:
            self.max_points -= 200
            self.values = [0] * self.max_points
            self.index = 0
            print(f"Ventana de tiempo reducida a {self.max_points} puntos.")
            plt.draw()

    def zoom_in_y(self, event):
        center = (self.y_max + self.y_min) / 2
        span = (self.y_max - self.y_min) / 2
        if span > 50:
            self.y_min += span * 0.1
            self.y_max -= span * 0.1
            plt.draw()

    def zoom_out_y(self, event):
        center = (self.y_max + self.y_min) / 2
        span = (self.y_max - self.y_min) / 2
        self.y_min = max(0, self.y_min - span * 0.1)
        self.y_max = min(1023, self.y_max + span * 0.1)
        plt.draw()

    def start(self):
        """Inicia la visualización"""
        if not self.ser:
            print("No se pudo conectar al puerto serial")
            return
        
        # Iniciar hilo para lectura de datos
        self.running = True
        serial_thread = threading.Thread(target=self.read_serial_data, daemon=True)
        serial_thread.start()
        
        # Configurar evento de teclado
        self.fig.canvas.mpl_connect('key_press_event', self.on_key_press)
        
        # Iniciar animación con parámetros optimizados
        self.add_buttons()
        ani = animation.FuncAnimation(self.fig, self.update_plot, interval=5,  # 5ms
                                    blit=True, cache_frame_data=False)
        
        # Configurar el backend para mejor rendimiento
        plt.rcParams['animation.html'] = 'html5'
        plt.rcParams['figure.facecolor'] = '#000000'
        plt.rcParams['axes.facecolor'] = '#1C1C1C'
        plt.rcParams['savefig.facecolor'] = '#000000'
        
        print("Visualización iniciada. Controles:")
        print("  'r' - Reiniciar datos")
        print("  't' - Aumentar umbral")
        print("  'y' - Reducir umbral")
        print("  'c' - Limpiar buffer serial")
        print("  'q' - Salir")
        
        try:
            plt.show()
        finally:
            self.close()

    def close(self):
        """Cierra la conexión serial y detiene los hilos"""
        self.running = False
        if self.ser and self.ser.is_open:
            try:
                self.ser.close()
            except:
                pass
        self.ser = None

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