# Privacidad, perfiles y sincronización

## Privacidad por defecto

Tankstellen es privacy-first. Su significado concreto:

- **Sin Google Play Services.** Sin Firebase. Sin Google Analytics.
- **Sin SDK de seguimiento de terceros.** Revisa `pubspec.yaml` en el código fuente — cero dependencias de analítica.
- **Sin cuenta.** La app funciona por completo sin registro.
- **Sin recolección de datos.** Nada sale de tu teléfono salvo que actives explícitamente la sincronización o pulses «Informar de un problema».
- **Código abierto.** Licencia MIT. Verifica tú mismo la afirmación de privacidad.

## Qué datos hay en tu teléfono

Todo lo que usa la app se almacena localmente en bases de datos Hive cifradas:

| Caja | Contenido | ¿Cifrado? |
|---|---|---|
| `settings` | Configuración de la app, país, idioma, unidades | Sí (AES) |
| `profiles` | Tus perfiles de búsqueda | Sí |
| `favorites` | Estaciones guardadas + sus datos | Sí |
| `cache` | Respuestas de API en caché, itinerarios | Sí |
| `priceHistory` | Registros locales de precios de 30 días | Sí |
| `alerts` | Tus reglas de alerta de precio | Sí |
| `obd2Baselines` | Referencias de consumo por vehículo | No (no PII) |
| `obd2TripHistory` | Registros de trayectos OBD2 | No (no PII) |

Las claves API (Alemania, OpenChargeMap, Supabase) se almacenan en el Android Keystore (respaldado por hardware), no en Hive.

## Permisos explicados

| Permiso | Por qué | ¿Puedo rechazarlo? |
|---|---|---|
| **Ubicación** (mientras se usa) | Búsqueda cercana, inicio de ruta | Sí — usa código postal en su lugar |
| **Bluetooth Scan + Connect** | Emparejar adaptador OBD2 | Sí — OBD2 es opcional |
| **Notificaciones** | Alertas de precio | Sí — las alertas no dispararán |
| **Cámara** | OCR del display del surtidor | Sí — escribe manualmente |
| **Internet** | Llamadas de API para precios | Obligatorio |

La app **nunca** solicita ubicación en segundo plano.

## Perfiles

Un **perfil** es un paquete de preferencias: país, tipo de combustible por defecto, radio, pantalla de inicio, unidades, servicios preferidos, vehículo. Usa perfiles si cambias de contexto a menudo:

- «Casa» — Alemania, E10, radio de 10 km, favoritos como inicio
- «Camino al trabajo» — Francia, Diésel, radio de 25 km, más barata como inicio
- «Vacaciones» — España, E95, mapa como inicio, filtro de Apple Pay activado

Cambia de perfil desde **Ajustes → Perfiles** o mediante el chip de perfil arriba a la derecha.

Siempre tienes al menos un perfil — la app crea uno por defecto en el primer arranque.

## TankSync (sincronización opcional en la nube)

TankSync es un backend **opcional** de Supabase que replica tus favoritos, alertas, estaciones ignoradas y valoraciones entre dispositivos. Es opt-in. Desactivado = nada sale de tu teléfono.

### Dos formas de usarlo

1. **Instancia comunitaria** — un proyecto Supabase compartido mantenido por la comunidad. Autenticación anónima. Configuración sencilla.
2. **Autoalojado** — despliega tu propia instancia de Supabase (el esquema SQL + las Edge Functions están en el repositorio). Mantienes la **plena propiedad de los datos** y no hay ningún tercero en absoluto.

### Configuración

**Ajustes → TankSync → Activar**. Después:

- **Comunitaria:** escanea el código QR del wiki o pega la URL + clave anónima manualmente.
- **Autoalojada:** pega la URL de tu proyecto + clave anónima.

La clave anónima se almacena en el Android Keystore.

### Qué se sincroniza

- Favoritos (estaciones)
- Alertas de precio
- Estaciones ignoradas
- Valoraciones (con un indicador de privacidad por valoración: local / privada-sincronizada / compartida públicamente)

### Resolución de conflictos

**Lo local siempre gana.** Si modificas un favorito en dos teléfonos al mismo tiempo, la última escritura en cada teléfono es la canónica para ese teléfono. La sincronización añade/modifica pero nunca borra en silencio — solo tu acción explícita de borrado dispara un borrado en el servidor.

## Exportar y restablecer datos

**Ajustes → Datos**:

- **Exportar todos los datos** → un único JSON que puedes archivar
- **Exportar histórico de precios** → CSV
- **Restablecer app** → borra todas las cajas locales y limpia el almacenamiento seguro. Irreversible.

## Derechos en el RGPD

Como por defecto no salen datos personales de la app, el derecho al borrado del RGPD se satisface desinstalando o con **Restablecer app**. Si usas TankSync, ve a **Ajustes → TankSync → Eliminar cuenta** para borrar tus datos del servidor antes de desinstalar.

Consulta [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md) para la política de privacidad completa.

---

**Siguiente:** [Solución de problemas y FAQ →](User-es-Troubleshooting-FAQ)
