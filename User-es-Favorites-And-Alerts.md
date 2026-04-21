# Favoritos y alertas de precio

## Favoritos

Marca cualquier estación como favorita pulsando el icono ★ en la pantalla de detalle o en una tarjeta de resultado de búsqueda.

La pestaña **Favoritos** muestra todas tus estaciones guardadas con precios en vivo. Los precios se actualizan automáticamente al abrir la pestaña (respetando la caché de la API de 5 minutos).

### Qué se guarda
Cada favorito almacena el ID de la estación, sus datos completos (dirección, servicios, pagos aceptados, etc.) y los últimos precios. De este modo, los favoritos funcionan **sin conexión** — los últimos precios conocidos se muestran incluso sin red.

### Orden
- Por precio (más baratos primero, por defecto)
- Por distancia desde ti
- Alfabético

### Acciones de deslizamiento

Sobre una tarjeta de favorito:

- **Deslizar a la derecha** — abre en tu app de navegación
- **Deslizar a la izquierda** — elimina de favoritos (con snackbar para deshacer)

### Sincronización entre dispositivos

Si activas **TankSync** (ver [Privacidad, perfiles y sincronización](User-es-Privacy-Profiles-Sync)), tus favoritos se replican entre dispositivos. La sincronización es local-first: tus cambios locales siempre prevalecen ante un conflicto.

## Alertas de precio

Una alerta es una regla del tipo «avísame cuando la E10 de la estación X baje de 1,65 €/L». Puedes crear una desde cualquier pantalla de detalle de estación.

### Crear una alerta

1. Pulsa **Crear alerta** en el detalle de la estación.
2. Elige el **tipo de combustible**.
3. Fija el precio **umbral**.
4. Opcionalmente: **activa entre** horas (p. ej. solo entre semana de 7 a 9).
5. Guarda.

### Cómo se comprueban las alertas

La app ejecuta una tarea en segundo plano:

- Cada **30 minutos** si el teléfono se está cargando
- Cada **1 hora** en los demás casos
- Solo cuando el teléfono tiene conexión de red

La tarea en segundo plano obtiene precios en vivo para todas las estaciones con alertas, compara cada uno con el umbral y, si algún precio baja por debajo, dispara una **notificación local**. Pulsa la notificación para saltar al detalle de la estación.

### Impacto en batería

La comprobación son unos pocos KB de tráfico de red, se ejecuta en una ranura en segundo plano gestionada por el sistema operativo y respeta el modo Doze. Se espera un coste de batería insignificante (< 0,5 % al día).

### Dejar de recibir alertas

Abre **Ajustes → Alertas**, o desliza a la izquierda sobre la tarjeta de la alerta para eliminarla. También puedes pausar una alerta (interruptor) sin borrarla.

### Notas y consejos

- **Las alertas no usan GPS** — solo las coordenadas en caché de la estación.
- Los umbrales son por **tipo de combustible**. Una misma estación puede tener varias alertas (una para E10 y otra para Diésel).
- Si has desactivado las notificaciones a nivel de sistema, el interruptor interno no disparará nada. Vuelve a activarlas en **Ajustes de Android → Aplicaciones → Tankstellen → Notificaciones**.

---

**Siguiente:** [Planificación de rutas →](User-es-Route-Planning)
