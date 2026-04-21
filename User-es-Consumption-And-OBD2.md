# Seguimiento de consumo y OBD2

La mitad «Conducción inteligente» del eslogan. Cada litro que no quemas es dinero ahorrado y CO₂ evitado.

## Registro de repostajes

En la pestaña **Consumo** (actívala en **Ajustes → Mostrar consumo**), pulsa **➕ Añadir repostaje**. Introduce:

- **Fecha** (automática = ahora)
- **Vehículo** — combustión o EV, desde tu perfil de vehículo
- **Tipo de combustible**
- **Litros / kWh**
- **Coste total**
- **Lectura del cuentakilómetros**
- Opcional: **estación**, **notas**

La app calcula:

- **L/100 km** (o MPG, según tus unidades)
- **€/L**
- **€/100 km**
- **CO₂ por trayecto** (usando el factor de combustión oficial de tu combustible)

## Eco-score por repostaje

A partir de v5.0, cada repostaje recibe una insignia que compara tus **L/100 km** con una media móvil de tus tres últimos repostajes del mismo combustible:

| Delta | Insignia | Significado |
|---|---|---|
| ≥ 3 % **mejor** | 🟢 Mejorando | Consumiste bastante menos que tu referencia |
| dentro de ±3 % | ⚪ Estable | Aproximadamente como de costumbre |
| ≥ 3 % **peor** | 🟠 Empeorando | Consumiste más — revisa presión de neumáticos, estilo de conducción, frío, baca |

**Fase de aprendizaje**: la insignia solo aparece cuando tienes al menos 4 repostajes del mismo tipo de combustible, para que la media móvil sea significativa.

## OCR del display del surtidor

En vez de escribir, pulsa el botón **📷 Escanear** y apunta la cámara al display del surtidor. La app lee los dígitos de 7 segmentos y rellena:

- Litros dispensados
- Coste total
- Precio por litro
- Número de surtidor (si se muestra)

Funciona mejor con el teléfono estable, buena iluminación y encuadre horizontal. Si algún valor parece incorrecto, pulsa para editar — el escaneo es un atajo, no un candado.

## Adaptador OBD2

Un **adaptador OBD2** es un pequeño dispositivo que se enchufa en el puerto de diagnóstico de tu coche (normalmente bajo el salpicadero) y expone datos del motor en tiempo real por Bluetooth: RPM, velocidad, caudal de combustible, MAF, carga del motor y el **cuentakilómetros** exacto.

### Adaptadores compatibles

Tankstellen reconoce automáticamente estos adaptadores:

- **vLinker FS** (Bluetooth Classic SPP) — recomendado, barato, fiable
- **vLinker FD/MC** (BLE)
- **OBDLink MX+** (BLE, el estándar de oro, más caro)
- **Carista OBD2** (BLE)
- **Veepeak BLE+**
- **ELM327 genérico** (BLE o Classic) — clones baratos

Cualquier adaptador compatible con ELM327 debería funcionar; los modelos específicos se detectan automáticamente para que la app aplique los retrasos de inicialización correctos.

### Emparejar un adaptador

1. Pon el contacto del coche en posición «on» (motor en marcha o llave en run).
2. Enchufa el adaptador al puerto OBD2.
3. En Tankstellen, ve a **Consumo → Añadir repostaje → Cuentakilómetros por OBD2** (o **Ajustes → OBD2 → Emparejar**).
4. Concede los permisos de **Bluetooth Scan** y **Bluetooth Connect** cuando se soliciten (Android 12+). En Android más antiguos concedes **Ubicación** — es un requisito del sistema operativo, no una elección de seguimiento.
5. Espera ~8 segundos al escaneo. La lista muestra todos los adaptadores compatibles detectados.
6. Pulsa tu adaptador para conectar. La app ejecuta el handshake de inicialización ELM327 (ATZ, ATE0, ATL0, ATH0, ATSP0) y confirma.

### Qué lee la app

Una vez conectada la app puede consultar:

- **Cuentakilómetros** — intenta el PID estándar A6, recurre al PID 31 y al Modo 22 del fabricante (basado en VIN) si tu coche no expone A6
- **Velocidad** (km/h), **RPM**, **carga del motor %**, **acelerador %**
- **Caudal instantáneo de combustible** (L/h) — vía PID 5E, o derivado de MAF (masa de aire) si no está disponible
- **Nivel de combustible %**

### Cuándo usarlo

- **Registrar un repostaje** — pulsa **Leer cuentakilómetros** para no tener que mirar el salpicadero
- **Grabación de trayecto** *(planificado)* — una sesión en vivo que registra velocidad/RPM/caudal para construir un resumen detallado del trayecto

### Problemas de conexión

Si el escaneo no muestra nada:

- El contacto del coche está apagado → enciéndelo.
- El adaptador no está alimentado → el LED azul debería estar fijo. Vuelve a enchufarlo.
- Bluetooth está apagado en el teléfono → actívalo.
- Un clon antiguo de ELM327 necesita un retraso de inicialización mayor → espera 30 s y reintenta.

Si el escaneo encuentra el adaptador pero la conexión falla con «**No responde**»: prueba otro puerto (algunos coches tienen dos), o gira brevemente el contacto a «arranque del motor».

Consulta [Solución de problemas](User-es-Troubleshooting-FAQ) para más soluciones.

---

**Siguiente:** [Histórico y predicciones de precios →](User-es-Price-History-And-Predictions)
