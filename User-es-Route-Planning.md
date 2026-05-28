# Planificación de ruta

Encuentra la parada adecuada para repostar en un viaje planificado — no solo "la más barata cerca de mí", sino "la más barata de camino".

## Iniciar una búsqueda por ruta

Pulsa el **FAB central de búsqueda** y cambia el origen a **Ruta** en la hoja de criterios. Introduce:

- **Inicio** — tu ubicación GPS actual, o escribe una ciudad/código postal de inicio
- **Destino** — ciudad, código postal o coordenadas
- **Tipo de combustible** — el combustible que buscas
- **Longitud de segmento** — a qué distancia deben estar las estaciones candidatas (de 50 a 1000 km)
- **Estrategia de búsqueda** — ver más abajo

El FAB permanece atenuado hasta que rellenes destino y tipo de combustible; un segundo toque lanza la búsqueda. La app consulta el servicio público de routing (OSRM) para calcular una polilínea, después muestrea estaciones candidatas cerca de la polilínea y obtiene sus precios.

## Los resultados parciales llegan en streaming

Una ruta puede cruzar varios países, y una API lenta no debería hacerte esperar al resto. La búsqueda por ruta ahora emite **resultados parciales** — a medida que cada país responde, sus estaciones aparecen en la lista y un pequeño banner indica qué fuentes siguen pendientes. Puedes pulsar un resultado barato en cuanto aparece sin esperar a que el país más lento termine.

## Las estrategias

### 🏆 Mejores paradas *(por defecto)*

Saca a la superficie las **3–5 estaciones más baratas de la ruta** como chips ordenados en la parte superior de la lista. Los desvíos se mantienen pequeños para que los chips sean realmente alcanzables. Esto es lo que la mayoría de conductores quiere: una lista corta, ordenada por precio, lista para pulsar.

### 🎯 Más barata

Elige la única estación de menor precio de toda la ruta.

Recomendada para: viajes largos en los que solo repostas una vez y quieres el máximo ahorro.

### ⚖️ Equilibrada

Puntúa cada candidata mediante una mezcla de precio y proximidad a la polilínea. Una estación a 5 km de la ruta pero 10 c/L más barata puede ganar; una a 50 km tiene que ser mucho más barata para ganar.

Recomendada para: trayectos diarios en los que un pequeño desvío es aceptable.

### 📏 Uniforme

Divide la ruta en segmentos iguales y sugiere una parada por segmento.

Recomendada para: trayectos largos transfronterizos en los que sabes que vas a repostar varias veces.

## Resultados

La lista de resultados muestra:

- **Distancia desde el inicio** — a qué punto de la ruta se sitúa cada estación
- **Desvío** — cuántos km extra añades frente a la ruta directa
- **Precio**
- **Ahorro vs. media** — comparado con la media de la ruta
- **Desliza a la derecha** — abre la estación en tu app de navegación

Cambia a **Todas las estaciones** si quieres ver todas las estaciones de la ruta, no solo las mejores paradas. El mapa muestra la polilínea y todos los pines.

## Consejos

- Activa **Evitar autopistas** en tu perfil si quieres que el router prefiera vías secundarias.
- Para rutas muy largas (>500 km), dale a la búsqueda unos segundos extra — muestrea muchas estaciones por país.
- Si el inicio es "GPS automático" y te quedas sin conexión, la búsqueda por ruta recurre a las últimas coordenadas fijas.
- Una ruta que cruce 3 o más países se irá rellenando progresivamente — el banner de resultados parciales te indica qué APIs siguen respondiendo.

## Itinerarios guardados

Pulsa **Guardar ruta** en la pantalla de resultados para conservarla para más adelante. Los itinerarios guardados aparecen en la parte superior del formulario de búsqueda por ruta; púlsalos para volver a lanzar la búsqueda con precios frescos.

---

**Ver también:** [Buscar estaciones](User-es-Finding-Stations) · [Favoritos y alertas](User-es-Favorites-And-Alerts)
**Siguiente:** [Carga eléctrica →](User-es-EV-Charging)
