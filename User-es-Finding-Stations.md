# Buscar estaciones

## El FAB central de búsqueda

Todas las pestañas de la barra inferior se articulan en torno a un gran **FAB de búsqueda** en el centro. Es el único punto de acción para encontrar estaciones en toda la app:

- **Desde cualquier pestaña** → abre la rama de Búsqueda.
- **En la vista de resultados o de Mapa** → abre la hoja de **Criterios** (tipo de combustible, radio, origen, modo ruta).
- **Dentro de la hoja de Criterios** → un segundo toque **lanza** la búsqueda.

El botón es consciente del contexto: su icono y texto cambian según lo que vaya a hacer, y en modo ruta queda atenuado hasta que introduces un destino. Los antiguos botones en línea "Buscar cerca" y "Buscar a lo largo de la ruta" han desaparecido — el FAB lo asume todo.

## Modos de búsqueda

En la hoja de criterios eliges cómo busca la app las estaciones:

### Cerca (GPS)
Usa tu ubicación actual. Elige:
- **Tipo de combustible** — Diesel, E5, E10, Super 98, LPG, CNG, o carga eléctrica (la lista se adapta a tu país)
- **Radio** — de 1 a 50 km
- **Orden** — por precio (por defecto) o por distancia

La lista de resultados muestra marca, dirección, estado de apertura, frescura ("hace 2 min") y precio.

### Por código postal
Escribe un código postal con el formato del país activo (5 dígitos en DE, 5 en FR, 4 en AT, etc.). Útil para comprobar precios antes de un viaje.

### Por ciudad
Escribe el nombre de la ciudad. La app utiliza OpenStreetMap Nominatim para geocodificar. Los resultados se cachean durante 24 horas.

### A lo largo de una ruta
Cambia el origen a **Ruta** e introduce un destino — consulta [Planificación de ruta](User-es-Route-Planning) para el flujo completo, incluido el modo "Mejores paradas".

## Filtros

Dentro de la hoja de criterios, pulsa la fila de filtros para acotar:

- **Abierto ahora** — excluye estaciones cerradas
- **Servicios** — lavadero, tienda, aseos, aire, pistola de agua a presión (cuando lo reporta la fuente de datos)
- **Métodos de pago aceptados** — Apple Pay, Google Pay, contactless, apps de marca, etc.
- **Estaciones ignoradas** — las estaciones ocultadas previamente siguen ocultas en todas las búsquedas

## Indicador de frescura

Cada resultado muestra cuándo se actualizó el precio. Colores:

- **Verde** — menos de 5 minutos
- **Amarillo** — de 5 a 30 minutos
- **Naranja** — hasta unas horas (sin conexión o caché obsoleta)
- **Borde rojo** — claramente obsoleto, más de un día

Si ves datos obsoletos, pulsa el botón de refrescar arriba. La app reintentará la API en vivo.

## Vista de mapa

Cambia a la pestaña **Mapa**. Cada estación visible es un pin:

- El **color** refleja el precio relativo al rango visible (verde = barato, rojo = caro)
- Los **marcadores de clúster** aparecen al alejar el zoom; púlsalos para acercar
- **Pulsa un pin** para ver una tarjeta compacta con precio y un botón de acción

Mantén pulsado el mapa para soltar un marcador personalizado y buscar desde ese punto.

El mapa usa OpenStreetMap — gratuito, sin dependencia de Google y totalmente respetuoso con la privacidad.

## Acciones de deslizamiento en las tarjetas de resultado

En cualquier tarjeta de estación de la lista:

- **Desliza a la derecha** — abre en tu app de navegación predeterminada (Google Maps, Waze, OsmAnd, Organic Maps)
- **Desliza a la izquierda** — oculta la estación de los resultados (puedes mostrarla de nuevo en **Ajustes → Estaciones ignoradas**)

## Detalle de estación

Pulsa una estación para ver:

- Una **cabecera de marca** destacada arriba — recurre en cascada a marca → nombre → calle, así que un Intermarché con campo de marca vacío sigue mostrando "Intermarché" en grande en vez de la dirección.
- Dirección completa + horario
- Todos los combustibles + precios (si se reportan) en una sección de precios dedicada
- Métodos de pago aceptados (y un atajo para lanzar la app de pago)
- Programas de fidelidad de marca aceptados
- Histórico de precio (últimos 30 días, si tu móvil ha grabado alguno)
- Recomendación de "mejor momento para repostar" (tras la fase de aprendizaje — consulta [Histórico de precio](User-es-Price-History-And-Predictions))
- Valora la estación (★ 1–5) — privada, privada con sincronización o compartida
- Añadir a favoritos
- Crear una alerta de precio

La AppBar superior es intencionadamente mínima — flecha de retroceso + acciones. El nombre de la estación y el chip del precio más barato vivían ahí antes, pero duplicaban la cabecera de marca del cuerpo, así que se han quitado. Tampoco hay ya la animación de entrada; la página aterriza limpia.

## Widget de la pantalla de inicio

Añade el widget Tankstellen a tu pantalla de inicio Android para ver los precios de un vistazo sin abrir la app.

- El widget muestra tu favorito más barato (o la estación más cercana) y el precio actual.
- Pulsa el widget — abre directamente el detalle de la estación. La ruta es correcta tanto si la app se había cerrado en frío como si seguía caliente en memoria.
- Pulsa el **icono de refresco** — vuelve a obtener precios en vivo en segundo plano sin abrir la app.
- Los precios en segundo plano se refrescan automáticamente cada 30 min (cargando) o cada 1 h (en otros casos), respetando Doze.

Si el widget muestra datos obsoletos y el icono de refresco no ayuda, consulta [Solución de problemas](User-es-Troubleshooting-FAQ#el-widget-de-pantalla-de-inicio-no-se-actualiza).

---

**Ver también:** [Favoritos y alertas](User-es-Favorites-And-Alerts) · [Planificación de ruta](User-es-Route-Planning)
**Siguiente:** [Favoritos y alertas →](User-es-Favorites-And-Alerts)
