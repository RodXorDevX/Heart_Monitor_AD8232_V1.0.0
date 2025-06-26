# Diagrama de Conexiones - Sensor AD8232 con ESP32

```
                    SENSOR AD8232
                ┌─────────────────┐
                │                 │
    RA ─────────┤ RA              │
                │                 │
    LA ─────────┤ LA              │
                │                 │
    RL ─────────┤ RL              │
                │                 │
                │ LO+ ── GPIO25 ──┤ ESP32
                │                 │
                │ LO- ── GPIO26 ──┤
                │                 │
                │ OUT ── GPIO34 ──┤
                │                 │
                │ 3.3V ─── 3.3V ───┤
                │                 │
                │ GND ──── GND ────┤
                └─────────────────┘

ELECTRODOS:
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   RA        │    │   LA        │    │   RL        │
│ (Brazo      │    │ (Brazo      │    │ (Pierna     │
│  Derecho)   │    │  Izquierdo) │    │  Derecha)   │
└─────────────┘    └─────────────┘    └─────────────┘
```

## Notas Importantes:

1.  **Alimentación**: El sensor AD8232 funciona a **3.3V**, que es el voltaje de operación nativo del ESP32. **No lo conectes a 5V.**
2.  **Pines Analógicos**: Se usa el pin `GPIO34`, que es un pin de solo entrada analógica (ADC1) en el ESP32, ideal para este tipo de sensor.
3.  **Tierra Común**: Asegúrate de que la tierra (GND) del sensor esté conectada a una de las tierras (GND) del ESP32 para tener una referencia de voltaje común.
4.  **Detección de Electrodos (Leads-Off)**: Los pines `LO+` y `LO-` se conectan a pines digitales para que el ESP32 pueda detectar si un electrodo se ha desconectado.

## Colocación de Electrodos:

Una configuración estándar (derivación II) es la siguiente:
- **RA (Brazo Derecho):** Cerca de la clavícula derecha o en el antebrazo derecho.
- **LA (Brazo Izquierdo):** Cerca de la clavícula izquierda o en el antebrazo izquierdo.
- **RL (Pierna Derecha):** En el torso, en el lado derecho, por debajo de la caja torácica. Actúa como referencia.

## Verificación de Conexiones:

1.  Conecta todos los cables según el diagrama.
2.  Sube el código al ESP32.
3.  Abre el visualizador de Python o un monitor serial a 115200 baudios.
4.  Si aparece el mensaje `"¡ADVERTENCIA! Los electrodos no están conectados correctamente."`:
    -   Verifica las conexiones físicas de los pines `LO+` y `LO-`.
    -   Comprueba que los electrodos estén firmemente adheridos a la piel.
    -   Asegúrate de que no haya óxido en los conectores de los electrodos. 