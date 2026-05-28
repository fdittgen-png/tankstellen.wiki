# Histórico y predicciones de precio

## Qué registra la app

Cada vez que buscas una estación, la app registra el precio actual localmente en tu móvil. Con el tiempo, esto construye un **histórico de precios de 30 días** por estación.

No se envía ningún dato de precio a ningún sitio. La grabación ocurre solo en tu dispositivo.

**Deduplicación:** solo un registro por estación y hora. Si buscas la misma estación cinco veces en 10 minutos, el histórico recibe una sola entrada.

**Retención:** los registros con más de 30 días se eliminan automáticamente.

## Ver el histórico

Abre la página de detalle de una estación. Debajo del bloque de precio actual verás:

- **Gráfico horario** — precio medio por cada hora del día, basado en los últimos 30 días
- **Gráfico por día de la semana** — precio medio por cada día de la semana
- **Mín / Máx / Med / Tendencia** — estadísticas resumen

La hora/día **más barata** se resalta en verde, la más cara en rojo.

## Recomendación de "mejor momento para repostar"

Si la app ha visto suficientes cambios de precio mostrará un banner como:

> 💡 **Los precios suelen bajar el martes de 18:00 a 20:00** — ahorra ~3,2 c/L

Es una recomendación simple y honesta basada en el patrón de tu histórico, no una predicción del futuro.

## La fase de aprendizaje

Para evitar dar consejos ruidosos o engañosos, la recomendación solo aparece cuando la app ha visto **al menos 10 registros de precio** para esa estación en los últimos 30 días. Por debajo de ese umbral el banner permanece oculto.

¿Cuánto tarda en aparecer el banner?

- Si buscas esta estación **a menudo** (a diario o desde favoritos), espera ~10 días.
- Si la estación también forma parte de una **alerta de precio**, la tarea en segundo plano graba precios cada 30–60 minutos — la fase de aprendizaje se completa en unas horas.
- Si la estación no es ni favorita ni alerta, las grabaciones solo ocurren cuando la buscas manualmente — pueden tardar semanas.

**Consejo:** añade una estación a favoritos o crea una alerta para acelerar la fase de aprendizaje.

## ¿Por qué no hay banner para mi favorita?

Las razones más habituales:

1. **Histórico insuficiente todavía** — espera a que la tarea en segundo plano complete varias ejecuciones.
2. **Los precios no han variado lo bastante** — si la diferencia máx-mín en 30 días es inferior a 0,1 c/L, no se muestra recomendación (no merecería la pena actuar).
3. **La estación solo tiene un tipo de combustible registrado** — el banner por combustible requiere al menos 10 muestras de ese combustible.

## Lo que el algoritmo *no* hace

Declaración honesta:

- **No es un pronóstico**. No predice el precio de mañana; resume lo que ha pasado en los últimos 30 días.
- **No conoce el tiempo ni el mercado del petróleo**.
- **No** usa datos de otros usuarios. Tu móvil, tu histórico.

Si quieres un verdadero pronóstico de mercado, sigue las noticias de precios de combustible de tu país. La función de la app aquí es detectar patrones **en tus datos locales** — p. ej. el sobreprecio del lunes por la mañana en tu región.

## Exportar

Ve a **Ajustes → Datos → Exportar histórico de precios** para obtener un CSV con cada registro: estación, combustible, precio y marca de tiempo. El archivo se guarda en la carpeta pública **Descargas** de tu dispositivo para que cualquier gestor de archivos pueda recogerlo.

---

**Ver también:** [Buscar estaciones](User-es-Finding-Stations) · [Favoritos y alertas](User-es-Favorites-And-Alerts)
**Siguiente:** [Privacidad, perfiles y sincronización →](User-es-Privacy-Profiles-Sync)
