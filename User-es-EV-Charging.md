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

## Clave API de OpenChargeMap *(opcional)*

OpenChargeMap funciona sin clave con un límite de frecuencia bajo. Para resultados más ágiles obtén una clave gratuita:

- Crea una cuenta en [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Pégala en **Ajustes → Claves API → OpenChargeMap**.

La clave se guarda de forma segura en el dispositivo (la misma caja fuerte que la clave de Alemania).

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
