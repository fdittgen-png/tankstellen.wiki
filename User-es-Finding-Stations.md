# Buscar estaciones

Tres formas de buscar, además de la vista de mapa.

## Modos de búsqueda

### Cercanas (GPS)
Usa tu ubicación actual. Elige:
- **Tipo de combustible** — Diésel, E5, E10, E98, GLP, GNC o carga EV
- **Radio** — de 1 a 50 km
- **Orden** — por precio (por defecto) o por distancia

La lista de resultados muestra marca, dirección, estado de apertura, frescura («hace 2 min») y precio.

### Por código postal
Escribe un código postal con el formato de tu país activo (5 dígitos en DE, 5 en FR, etc.). Útil para comprobar precios antes de un viaje.

### Por ciudad
Escribe el nombre de una ciudad. La app usa OpenStreetMap Nominatim para geocodificar. Los resultados se almacenan en caché durante 24 horas.

## Filtros

Pulsa el icono del filtro para acotar:

- **Abierta ahora** — excluye las estaciones cerradas
- **Servicios** — lavado, tienda, aseos, aire, lavado a presión (cuando los reporte la fuente de datos)
- **Medios de pago aceptados** — Apple Pay, Google Pay, contactless, apps de marca, etc.
- **Estaciones ignoradas** — las estaciones ocultadas previamente permanecen ocultas en todas las búsquedas

## Indicador de frescura

Cada resultado muestra cuándo se actualizó el precio por última vez. Colores:

- **Verde** — menos de 5 minutos
- **Amarillo** — entre 5 y 30 minutos
- **Naranja** — hasta unas pocas horas (sin conexión o caché obsoleta)
- **Rojo con borde** — claramente obsoleto, más de un día

Si ves datos antiguos, pulsa el botón de actualizar arriba. La app reintentará la API en vivo.

## Vista de mapa

Cambia a la pestaña **Mapa**. Cada estación visible es un pin:

- **El color** refleja el precio relativo al rango visible (verde = barato, rojo = caro)
- **Marcadores agrupados** aparecen al alejar el zoom; púlsalos para acercarte
- **Pulsa un pin** para ver una ficha compacta con el precio y un botón de acción

Mantén pulsado el mapa para soltar un marcador personalizado y buscar desde ese punto.

El mapa usa OpenStreetMap — gratuito, sin dependencia de Google y totalmente respetuoso con la privacidad.

## Acciones de deslizamiento en las tarjetas de resultado

Sobre cualquier tarjeta de estación en la lista:

- **Deslizar a la derecha** — abre la estación en tu app de navegación por defecto (Google Maps, Waze, OsmAnd, Organic Maps)
- **Deslizar a la izquierda** — oculta la estación de los resultados (puedes mostrarla de nuevo en **Ajustes → Estaciones ignoradas**)

## Detalle de la estación

Pulsa una estación para ver:

- Dirección completa + horario
- Todos los tipos de combustible + precios (si se reportan)
- Medios de pago aceptados (y un acceso directo para lanzar la app de pago)
- Programas de fidelización de marca aceptados
- Histórico de precios (últimos 30 días, si tu teléfono ha registrado alguno)
- Recomendación del «mejor momento para repostar» (tras la fase de aprendizaje — ver [Histórico de precios](User-es-Price-History-And-Predictions))
- Valorar la estación (★ 1-5) — privada, privada-con-sincronización o compartida
- Añadir a favoritos
- Crear una alerta de precio

---

**Siguiente:** [Favoritos y alertas →](User-es-Favorites-And-Alerts)
