# OBRAS SOCIALES

Obras sociales con convenio vigente. Son fuente de derivaciones y suman al atractivo del centro.

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Nuevas obras sociales** (desde una nube) | **Gestión de convenios** (← `<PERSONAL ADMINISTRATIVO>`, `<COMERCIALES>`), **Condiciones ofrecidas**, **Atractivo para médicos y obras sociales** | Una obra social no llega "atraída" como un médico: firma un convenio negociado si le convienen las condiciones (aranceles, cartera) y el centro le sirve a sus afiliados. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Obras sociales que rescinden el convenio** (hacia una nube) | OBRAS SOCIALES, Condiciones ofrecidas, Atractivo para médicos y obras sociales | Rescinde si las condiciones o el servicio dejan de convenirle. |

## Decisiones
- La entrada se replanteó porque "Beneficios ofrecidos" (pensado para médicos) no convencía al equipo para obras sociales. Se evaluaron tres enfoques (atractivo, negociación con condiciones, demanda de afiliados) y se combinaron.
- El equipo sacó luego `<PACIENTES>` de las dos canillas.
- No se renombró el stock a "CONVENIOS CON OBRAS SOCIALES".
  - *Por qué:* se usa en varias ecuaciones. Si se renombra, conviene hacerlo desde Vensim.
- Alimenta **Nuevos pacientes** y el **Atractivo de nuestro centro de diagnóstico**.

## Pendientes
- *Condiciones ofrecidas* todavía no tiene causas.
