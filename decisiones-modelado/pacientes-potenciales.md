# PACIENTES POTENCIALES

Personas que pueden necesitar un estudio y todavía no eligieron dónde hacérselo.

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Nuevos pacientes** (desde una nube) | `<MEDICOS REFERENTES>`, `<OBRAS SOCIALES>` | Son las dos fuentes de derivaciones. Sin esta entrada el sistema solo podía perder pacientes. |
| **Realizaron su práctica con nosotros** (desde PACIENTES) | (sin causas por ahora) | Lazo del pizarrón: después del turno, el paciente vuelve a ser potencial para estudios futuros. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Nos eligen** (→ PACIENTES) | Comparador de atractivo | El paciente elige según cómo nos compara con la competencia. |
| **Eligen a la competencia** (→ PACIENTES DE LA COMPETENCIA) | Comparador de atractivo | Es la contracara de la elección anterior. |

## Variables asociadas
- **Comparador de atractivo** compara *Atractivo de nuestro centro de diagnóstico* con *Atractivo de la competencia*.
  - *Por qué:* la competencia entra como una elección relativa, no como una fuga fija.
- **Atractivo de nuestro centro de diagnóstico** depende de CALIDAD DE LOS EQUIPOS, INFRAESTRUCTURA EDILICIA, OBRAS SOCIALES, TIPOS DE PRÁCTICAS y PACIENTES (cantidad).
  - *Por qué:* son los factores que definió el equipo. La cantidad de pacientes se sumó a pedido del equipo.
- **Atractivo de la competencia**: exógeno por ahora.

## Decisiones descartadas
- Un stock intermedio de "atendidos" con demora de retorno (propuesta del agente, no adoptada por ahora).

## Pendientes
- Hoy *Nos eligen* y *Eligen a la competencia* no dependen del propio stock. Para simular deberían hacerlo (Sterman, cap. 6–7: un flujo de salida depende de su stock).
