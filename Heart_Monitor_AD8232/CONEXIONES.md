# Diagrama de Conexiones - Sensor AD8232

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
                │ LO+ ──── D2 ────┤ ARDUINO UNO
                │                 │
                │ LO- ──── D3 ────┤
                │                 │
                │ OUT ──── A0 ────┤
                │                 │
                │ 3.3V ─── 3.3V ──┤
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

1. **Alimentación**: El sensor AD8232 requiere 3.3V, NO 5V
2. **Electrodos**: Usar electrodos adhesivos de ECG
3. **Conexiones**: Asegurar conexiones firmes y sin oxidación
4. **Tierra**: El electrodo RL actúa como tierra de referencia

## Colocación de Electrodos:

```
    RA (Brazo Derecho)     LA (Brazo Izquierdo)
           │                       │
           │                       │
           └───────────────────────┘
                    │
                    │
                    │
              RL (Pierna Derecha)
```

## Verificación de Conexiones:

1. Conectar todos los cables
2. Subir el código al Arduino
3. Abrir el Monitor Serial
4. Si aparece "Los electrodos no están conectados correctamente":
   - Verificar conexiones físicas
   - Comprobar que los electrodos estén bien adheridos
   - Asegurar que no haya oxidación en los contactos 