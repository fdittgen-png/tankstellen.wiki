# Favoritos y alertas de precio

## Favoritos

Marca cualquier estación como favorita pulsando el icono ★ en la pantalla de detalle o en una tarjeta de resultado.

La pestaña **Favoritos** muestra todas las estaciones guardadas con precios en vivo. Los precios se refrescan automáticamente al abrir la pestaña (respetando la caché de API de 5 minutos).

### Qué se guarda
Cada favorito guarda el ID de la estación, sus datos completos (dirección, servicios, métodos de pago aceptados, etc.) y los últimos precios. Así los favoritos funcionan **sin conexión** — los últimos precios conocidos se muestran incluso sin red.

### Orden
- Por precio (más barato primero, por defecto)
- Por distancia a ti
- Alfabético

### Acciones de deslizamiento

En una tarjeta de favorito:

- **Desliza a la derecha** — abre en tu app de navegación
- **Desliza a la izquierda** — elimina de favoritos (con snackbar para deshacer)

### Disposición dividida en horizontal y tableta

En móviles en vertical, Favoritos y Alertas de precio viven tras un selector de pestañas en la parte superior. En **móviles en horizontal** y en **cualquier dispositivo más ancho que 600 dp** (la mayoría de tabletas), los dos paneles se muestran **uno al lado del otro** con un divisor vertical — favoritos a la izquierda, alertas a la derecha. Sin conmutar pestañas.

Esto aplica tanto a favoritos de gasolineras como a los de carga eléctrica; el panel derecho sigue siendo la lista de alertas en ambos casos.

### Sincronización entre dispositivos

Si activas **TankSync** (consulta [Privacidad, perfiles y sincronización](User-es-Privacy-Profiles-Sync)), tus favoritos se replican entre dispositivos. La sincronización es local-first: tus cambios locales siempre ganan en caso de conflicto. TankSync es **opcional**; no se sube nada hasta que activas el interruptor.

## Alertas de precio

Una alerta es una regla del tipo "avísame cuando el E10 en la estación X baje de 1,65 €/L". Puedes crear una desde cualquier página de detalle de estación.

### Crear una alerta

1. Pulsa **Crear alerta** en el detalle de la estación.
2. Elige el **tipo de combustible**.
3. Fija el precio **umbral**.
4. Opcional: **activa entre** horas (p. ej. solo entre semana de 7 a 9).
5. Guarda.

### Cómo se comprueban las alertas

La app ejecuta una tarea en segundo plano:

- Cada **30 minutos** si el móvil está cargando
- Cada **1 hora** en otro caso
- Solo cuando el móvil tiene conexión

La tarea en segundo plano obtiene los precios en vivo de todas las estaciones con alerta, compara cada uno con el umbral y, si alguno cae por debajo, dispara una **notificación local**. Pulsa la notificación para saltar al detalle de la estación.

### Impacto en la batería

La comprobación son unos pocos KB de tráfico de red, se ejecuta en una franja de fondo gestionada por el sistema operativo y respeta el modo Doze. El coste estimado de batería es insignificante (< 0,5 % al día).

### Dejar de recibir alertas

Abre **Ajustes → Alertas** o desliza a la izquierda en la tarjeta de alerta para borrarla. También puedes pausar una alerta (interruptor) sin borrarla.

### Notas y consejos

- **Las alertas no usan GPS** — solo las coordenadas en caché de la estación.
- Los umbrales son por **tipo de combustible**. Una misma estación puede tener varias alertas (una para E10, otra para Diesel).
- Si has desactivado las notificaciones a nivel del sistema, el interruptor de la app no disparará nada. Reactívalas en **Ajustes de Android → Aplicaciones → Tankstellen → Notificaciones**.

---

**Ver también:** [Buscar estaciones](User-es-Finding-Stations) · [Histórico y predicciones de precio](User-es-Price-History-And-Predictions)
**Siguiente:** [Planificación de ruta →](User-es-Route-Planning)
