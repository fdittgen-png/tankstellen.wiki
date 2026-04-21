# Carga EV

Tankstellen no es solo para combustible — integra datos de estaciones de carga EV en todo el mundo a través de [OpenChargeMap](https://openchargemap.org).

## Activar EV

Abre **Ajustes → Vehículos** y crea un perfil de vehículo EV, o activa el interruptor **Mostrar EV en el mapa** en la superposición del mapa.

Un perfil de vehículo EV tiene:

- **Capacidad de batería** (kWh)
- **Potencia máxima de carga AC** (kW)
- **Potencia máxima de carga DC** (kW)
- **Conectores admitidos** — Tipo 2, CCS, CHAdeMO, Tesla, Schuko, Tipo 1, 3 polos

Cuando buscas, la app filtra las estaciones para mostrar solo las compatibles con los conectores de tu vehículo.

## Clave API de OpenChargeMap *(opcional)*

OpenChargeMap funciona sin clave con un límite de peticiones lento. Para obtener resultados más rápidos consigue una clave gratuita:

- Crea una cuenta en [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Pégala en **Ajustes → Claves API → OpenChargeMap**.

La clave se almacena de forma segura en el dispositivo (mismo contenedor que la clave de Alemania).

## Búsqueda

Desde la pestaña principal **Búsqueda**, elige el tipo de combustible **EV**. También puedes usar:

- **Búsqueda por radio** — igual que para combustible, pero devuelve estaciones de carga
- **Filtros**: tipos de conector, kW mínimos, solo estaciones disponibles ahora (estado en tiempo real cuando se reporta)

Las estaciones EV aparecen como pins azules en el mapa. La intensidad del color refleja la potencia de carga (azul claro = AC lento, azul oscuro = DC rápido).

## Detalle de estación (EV)

Una página de detalle de estación EV muestra:

- **Conectores** — tipo, cantidad, potencia máxima por conector
- **Tarifa** — precio por kWh cuando se conoce (no todos los operadores lo publican)
- **Red** — p. ej. Ionity, Fastned, Tesla
- **Estado de disponibilidad** — en tiempo real cuando se reporta
- **Servicios** — comida, aseos, tiendas
- **Horario** — 24/7 o el indicado por el operador
- **Reseñas** — de usuarios de OpenChargeMap

## Favoritos y alertas

Las estaciones EV se pueden marcar como favoritas igual que las de combustible. Las alertas de precio son menos útiles para la carga porque la mayoría de los operadores usa tarifas planas por kWh — pero las alertas de disponibilidad de conector están en la hoja de ruta.

## Transfronterizo

Las versiones anteriores filtraban silenciosamente las estaciones fuera de tu «país activo». Esto se eliminó a propósito — si conduces de Alemania a Francia verás la infraestructura de carga de ambos países en el mismo mapa.

---

**Siguiente:** [Consumo y OBD2 →](User-es-Consumption-And-OBD2)
