# MEDICOS REFERENTES

Médicos que nos derivan pacientes.

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Nuevos médicos referentes** (desde una nube) | **Beneficios ofrecidos** (← `<COMERCIALES>`), **Atractivo para médicos y obras sociales** | Los comerciales visitan a los médicos y les ofrecen beneficios, y el médico deriva si el centro le resulta atractivo para sus pacientes. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Médicos que dejan de derivarnos** (hacia una nube) | MEDICOS REFERENTES, Atractivo para médicos y obras sociales, Atractivo de la competencia, Abandonan por mala experiencia | El médico se va si otro centro le resulta mejor o si sus pacientes vuelven disconformes. |

## Decisiones
- **Atractivo para médicos y obras sociales** es una variable propia ubicada junto a estos stocks. Depende de `<PACIENTES>`, `<CALIDAD DE LOS EQUIPOS>`, `<INFRAESTRUCTURA EDILICIA>` y `<TIPOS DE PRÁCTICAS>`.
  - *Por qué:* las auxiliares no se repiten ni se traen con flechas que crucen el diagrama. Se arma una variable local con sombras de stocks (convención del equipo).
- Se eligió una sola salida.
  - *Por qué:* es más simple. Se descartó separarla en "se pasan a la competencia" y "se retiran".
- Alimenta **Nuevos pacientes** en PACIENTES POTENCIALES.
