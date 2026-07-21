# Carga eléctrica

Tankstellen no es solo para combustible — integra los datos de estaciones de carga eléctrica de todo el mundo a través de [OpenChargeMap](https://openchargemap.org).

## Activar EV

Abre **Ajustes → Vehículos** y crea un perfil de vehículo eléctrico, o activa el interruptor **Mostrar EV en el mapa** en la superposición del mapa.

Un perfil de vehículo eléctrico contiene:

- **Capacidad de batería** (kWh)
- **Potencia máxima de carga en AC** (kW)
- **Potencia máxima de carga en DC** (kW)
- **Conectores soportados** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3-pin

Cuando buscas, la app filtra las estaciones para mostrar solo las compatibles con los conectores de tu vehículo.

## OpenChargeMap

Todos los datos de carga EV de la app provienen de [OpenChargeMap](https://openchargemap.org) (OCM) — el mayor registro abierto de estaciones de carga del mundo, mantenido por su comunidad.

### Cómo lo usa la app

La app consulta la API POI de OCM en directo para la zona que estás mirando:

- **Superposición del mapa** — con **Mostrar EV en el mapa** activado, se recuperan los cargadores alrededor del centro del mapa y se dibujan como pines azules.
- **Búsqueda EV** — elegir el tipo **EV** en la hoja de criterios lanza una búsqueda por radio contra OpenChargeMap.

Las estaciones recuperadas se guardan en caché en el dispositivo, así que los últimos resultados siguen visibles sin conexión. Si OpenChargeMap no responde, la app recurre a un pequeño **conjunto de datos de demostración** integrado en lugar de un mapa vacío — si ves el mismo puñado de estaciones genéricas por todas partes, es ese respaldo avisándote de que la carga en directo falló (revisa la conexión o la clave API).

### Solicitar tu propia clave API gratuita

La app incluye una clave OpenChargeMap compartida integrada, así que **los datos EV funcionan desde el primer momento, sin configuración**. Aun así puedes usar una clave personal: obtienes tu propio límite de peticiones (la clave compartida se limita entre todos los usuarios) y OpenChargeMap ve el uso real de sus datos. La clave es gratuita:

1. Crea una cuenta en [openchargemap.org](https://openchargemap.org) — **Sign In → Register**.
2. Con la sesión iniciada, abre **My Profile → My Apps** ([map.openchargemap.io/#/profile/applications](https://map.openchargemap.io/#/profile/applications)).
3. Elige **Register an Application**, escribe una breve descripción (p. ej. «uso personal») y envía. Tu **clave API** (un UUID como `123e4567-…`) se genera al instante.

### Configurar la clave en la app

Copia la clave y pégala en **Ajustes → Claves API → OpenChargeMap**. Se guarda en el almacenamiento seguro del dispositivo (la misma caja fuerte que la clave de Alemania), nunca sale de tu dispositivo y solo se envía al propio OpenChargeMap. Vacía el campo para volver a la clave compartida integrada.

### Contribuir

OpenChargeMap son datos abiertos mantenidos por su comunidad. Si falta un cargador o hay un error, inicia sesión en [openchargemap.org](https://openchargemap.org) y añádelo o corrígelo allí — la app recoge la corrección en la siguiente carga, igual que cualquier otra app basada en OCM.

## Búsqueda

Pulsa el **FAB central de búsqueda**, elige el tipo de combustible **EV** en la hoja de criterios y lanza la búsqueda. También puedes usar:

- **Búsqueda por radio** — igual que para combustible, pero devuelve estaciones de carga
- **Filtros**: tipos de conector, kW mínimos, solo estaciones disponibles ahora mismo (estado en tiempo real cuando se reporta)

Las estaciones EV aparecen como pines azules en el mapa. La intensidad del color refleja la potencia de carga (azul claro = AC lenta, azul oscuro = DC rápida).

## Detalle de estación (EV)

Una página de detalle de estación EV muestra:

- **Conectores** — tipo, cantidad y potencia máxima por conector
- **Tarifa** — precio por kWh cuando se conoce (no todos los operadores la publican)
- **Red** — p. ej. Ionity, Fastned, Tesla
- **Estado de disponibilidad** — en tiempo real cuando se reporta
- **Servicios** — comida, aseos, tiendas
- **Horario** — 24/7 o el que especifique el operador
- **Reseñas** — de los usuarios de OpenChargeMap

## Favoritos y alertas

Las estaciones EV se pueden marcar como favoritas igual que las de combustible. En móviles en horizontal y tabletas, la lista de favoritos y el panel de alertas se muestran **lado a lado** (consulta [Favoritos y alertas](User-es-Favorites-And-Alerts)). Las alertas de precio son menos útiles para la carga porque la mayoría de operadores usan tarifas planas por kWh — pero las alertas de disponibilidad de conector están en la hoja de ruta.

## Cruce de fronteras

Versiones anteriores filtraban silenciosamente las estaciones fuera del "país activo". Esto se quitó intencionadamente — si conduces de Alemania a Francia ves la infraestructura de carga de ambos países en el mismo mapa. Con 17 países soportados y la cobertura mundial de OpenChargeMap, los viajes por carretera cruzando fronteras funcionan sin configurar nada.

---

**Ver también:** [Buscar estaciones](User-es-Finding-Stations) · [Planificación de ruta](User-es-Route-Planning)
**Siguiente:** [Consumo y OBD2 →](User-es-Consumption-And-OBD2)
