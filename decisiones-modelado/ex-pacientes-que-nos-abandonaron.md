# EX PACIENTES QUE NOS ABANDONARON

Pacientes perdidos por una mala experiencia con nosotros.

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Abandonan por demora** (desde una nube) | `<PACIENTES>` | Pacientes que se van porque esperan demasiado. |
| **Abandonan por mala experiencia** (desde una nube) | `<PACIENTES>` | Pacientes disconformes con la atención. |

## Decisiones
- Los dos abandonos son **ingresos desde una nube** asociados a PACIENTES, no caños que salen de PACIENTES.
  - *Por qué:* lo decidió el equipo ("los ingresos son con la flecha desde la nube").
  - **Consecuencia:** PACIENTES no baja cuando alguien abandona.
- *Abandonan por mala experiencia* también alimenta *Médicos que dejan de derivarnos*.
  - *Por qué:* si los pacientes vuelven disconformes, el médico deja de mandarlos.

## Salidas
- Ninguna.

## Pendientes
- Decidir si los abandonos deben restar de PACIENTES.
