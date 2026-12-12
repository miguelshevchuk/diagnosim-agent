# EQUIPOS

Equipos de diagnóstico (RX, TC, RM, ecografía, etc.).

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Ingreso de equipos** (desde una nube) | **Compra de equipos** (← `<INFRAESTRUCTURA EDILICIA>`) | Los equipos entran por compra, y la compra depende de tener espacio. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Desafectación de equipos** (hacia una nube) | `<CALIDAD DE LOS EQUIPOS>`, `<INFRAESTRUCTURA EDILICIA>` | Se dan de baja cuando su calidad cae o cuando cambia el espacio disponible. |

## Decisiones
- El equipo reorganizó la dependencia: infraestructura alimenta *Compra de equipos*, y *Compra de equipos* alimenta *Ingreso de equipos*.
- `<CALIDAD DE LOS EQUIPOS>` va como sombra aunque el stock esté cerca.
  - *Por qué:* todos los stocks asociados se ven igual.
- Alimenta: calidad (*Ingreso de calidad*), tipos de prácticas y Gastos.

## Pendientes
- Capacidad de atención (equipos × estudios por equipo) que limite *Realizaron su práctica*.
