# CAJA

Dinero disponible del centro.

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Facturación** (desde una nube) | `<PACIENTES>`, PRÁCTICAS PROMEDIO POR PACIENTE, PRECIO PROMEDIO POR PRACTICA | Lo facturado sale de los pacientes, las prácticas que se hace cada uno y el precio de cada práctica. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Gastos** (hacia una nube) | `<TECNICOS Y LABORATORISTAS>`, `<PERSONAL ADMINISTRATIVO>`, `<COMERCIALES>`, `<EQUIPOS>`, `<INFRAESTRUCTURA EDILICIA>`, `<INSUMOS>` | Son los stocks que generan gasto: sueldos, amortización y mantenimiento, alquiler y expensas, y compras. |

## Decisiones
- Se dejaron afuera de Gastos:
  - Pacientes, médicos y obras sociales, porque generan ingresos.
  - Calidad y tipos de prácticas, porque su costo ya se refleja en equipos e insumos.
  - Ex pacientes, porque no generan costo.

## Pendientes
- *Facturación* usa el stock PACIENTES (personas esperando) y no el flujo de atendidos (*Realizaron su práctica*). Además, en unidades, pacientes × prácticas × $ da $, no $/mes.
