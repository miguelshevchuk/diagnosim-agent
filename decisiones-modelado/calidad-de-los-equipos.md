# CALIDAD DE LOS EQUIPOS

Estado o nivel tecnológico promedio del parque de equipos. Es un recurso intangible.

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Ingreso de calidad** (desde una nube) | **Mantenimiento**, `<EQUIPOS>` | La calidad sube con el mantenimiento y con el parque de equipos. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Pérdida de calidad** (hacia una nube) | **Tiempo**, **Uso** | Los equipos se degradan con los años y con el uso. |

## Decisiones
- Estructura original del equipo (stock con degradación por tiempo y uso).
- *Mantenimiento* y `<EQUIPOS>` se agregaron a pedido del equipo.
- Alimenta: los dos atractivos y Desafectación de equipos.

## Pendientes
- "Tiempo" se confunde con la variable `Time` de Vensim. Conviene renombrarla, por ejemplo a "Obsolescencia".
- *Uso* podría depender de los pacientes atendidos.
