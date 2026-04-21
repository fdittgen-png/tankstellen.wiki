# Histórico y predicciones de precios

## Qué registra la app

Cada vez que buscas una estación, la app registra localmente el precio actual en tu teléfono. Con el tiempo, se construye un **histórico de precios de 30 días** por estación.

No se envía ningún dato de precio a ninguna parte. El registro ocurre solo en tu dispositivo.

**Deduplicación:** solo un registro por estación y por hora. Si buscas la misma estación cinco veces en 10 minutos, el histórico solo obtiene una entrada.

**Retención:** los registros con más de 30 días se eliminan automáticamente.

## Ver el histórico

Abre una página de detalle de estación. Debajo del bloque de precio actual verás:

- **Gráfico por hora** — precio medio para cada hora del día, basado en los últimos 30 días
- **Gráfico por día de la semana** — precio medio para cada día de la semana
- **Mín / Máx / Media / Tendencia** — estadísticas resumidas

La hora/día **más barata** se destaca en verde, la más cara en rojo.

## Recomendación del «mejor momento para repostar»

Si la app ha visto suficientes cambios de precio mostrará un banner como:

> 💡 **Los precios suelen bajar los martes de 18:00 a 20:00** — ahorras ~3,2 c/L

Es una recomendación simple y honesta basada en el patrón de tu histórico, no una predicción del futuro.

## La fase de aprendizaje

Para evitar dar consejos con ruido o engañosos, la recomendación solo aparece cuando la app ha visto **al menos 10 registros de precio** para esa estación en los últimos 30 días. Por debajo de ese umbral el banner permanece oculto.

¿Cuánto tarda en aparecer el banner?

- Si buscas esta estación **a menudo** (a diario o desde favoritos), cuenta con ~10 días.
- Si la estación también forma parte de una **alerta de precio**, la tarea en segundo plano registra precios cada 30-60 minutos — la fase de aprendizaje se completa en unas horas.
- Si la estación no es ni favorita ni tiene alerta, los registros solo ocurren cuando la buscas manualmente — puede tardar semanas.

**Consejo:** añade una estación a favoritos o crea una alerta para acelerar la fase de aprendizaje.

## ¿Por qué no hay banner para mi favorito?

Las razones más habituales:

1. **Todavía no hay suficiente histórico** — espera a que la tarea en segundo plano complete varias ejecuciones.
2. **Los precios no han variado de forma significativa** — si la diferencia máx-mín a lo largo de los 30 días es inferior a 0,1 c/L, no se muestra recomendación (no valdría la pena actuar en consecuencia).
3. **La estación solo tiene un tipo de combustible registrado** — el banner por tipo de combustible necesita al menos 10 muestras de ese combustible.

## Lo que el algoritmo *no* hace

Declaración honesta:

- **No es un pronóstico**. No predice el precio de mañana; resume lo que ha ocurrido en los últimos 30 días.
- **No conoce el tiempo ni el mercado del petróleo**.
- **No** usa datos de otros usuarios. Tu teléfono, tu histórico.

Si quieres una predicción real del mercado, sigue las noticias de precios de combustible de tu país. El trabajo de la app aquí es detectar patrones **en tus datos locales** — por ejemplo, el margen de tu región los lunes por la mañana.

## Exportar

Ve a **Ajustes → Datos → Exportar histórico de precios** para obtener un CSV con cada registro: estación, combustible, precio, marca temporal. Útil si quieres construir tu propio análisis.

---

**Siguiente:** [Privacidad, perfiles y sincronización →](User-es-Privacy-Profiles-Sync)
