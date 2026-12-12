# INFRAESTRUCTURA EDILICIA

Superficie (m²) disponible para salas, espera y atención.

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Ampliación edilicia** (desde una nube) | **Alquiler**, **Obra propia** (ambos ← `<PACIENTES POTENCIALES>`) | Se amplía cuando crece la demanda potencial, ya sea alquilando o construyendo. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Espacio desafectado** (hacia una nube) | **Venta**, **Alquiler a terceros** | El espacio que sobra se vende o se alquila a terceros. |

## Decisiones
- *Alquiler* y *Obra propia* dependen directamente de la sombra `<PACIENTES POTENCIALES>`, sin una variable intermedia de "aumento".
  - *Por qué:* lo eligió el equipo.
- **Descartado:** el stock separado ESTADO EDILICIO (mantenimiento y deterioro), la salida "espacio que pierde la habilitación" y el stock OBRA EN CURSO (demora de obra).
- **Descartado:** las dependencias de EQUIPOS, PACIENTES, TIPOS DE PRÁCTICAS y Caja que había agregado el agente.
  - *Por qué:* no las pidió el equipo.
- Alimenta: atractivos, contrataciones y despidos de personal, Compra de equipos, Desafectación de equipos, insumos y Gastos.

## Pendientes
- Causas de *Venta* y *Alquiler a terceros*.
