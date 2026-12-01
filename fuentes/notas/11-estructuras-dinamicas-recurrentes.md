---
fuente: 11-estructuras-dinamicas-recurrentes
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa)
capitulo: Módulo 11 — Estructuras dinámicas recurrentes (arquetipos, parte I)
paginas_pdf: 7
---
# Estructuras dinámicas recurrentes: arquetipos sistémicos (parte I)

## Resumen
Introduce los arquetipos: combinaciones típicas de lazos que se repiten en contextos muy distintos y que, por eso, comparten efectos, puntos de apalancamiento y soluciones. Las referencias son Senge (1990) y Kim y Anderson (2007). Desarrolla cuatro: Soluciones que fallan, Corrimiento de objetivos, Escalada de conflictos y Crecimiento e inversiones insuficientes. En casi todos el elemento clave es una demora que hace parecer que la solución rápida funciona, o que la solución de fondo no lo hace.

## Conceptos clave
- **Arquetipo sistémico**: mapa de lazos causales genérico que representa una situación típica y recurrente en empresas o en relaciones sociales. Reconocerlo permite trasladar diagnósticos y palancas. (p. 1)
- **Soluciones que fallan (Fixes that Fail)**: un lazo B (el problema y la medida correctiva) más un lazo R de consecuencia no deseada de la misma medida, que aparece con demora y deshace lo logrado. (p. 1–2)
- **Clave de Soluciones que fallan**: la demora entre la corrección y el efecto no deseado genera una falsa sensación de éxito. La salida es anticipar los efectos demorados y atacar la causa (adecuar costos o ingresos). (p. 2)
- **Corrimiento de objetivos (Drifting Goals)**: ante una brecha entre la meta y la realidad, la acción correctiva es lenta (con demora); como parece no funcionar, crece la presión para relajar la meta, que es inmediata y fácil. El sistema tiende al camino fácil y la meta se erosiona. (p. 2–3)
- **Escalada (Escalation)**: cuando una parte mejora su posición relativa, la otra lo percibe como amenaza y aumenta su actividad, lo que a su vez amenaza a la primera. El ciclo solo termina por acuerdo y congelamiento de posiciones. (p. 3–4)
- **Crecimiento e inversiones insuficientes (Growth and Underinvestment)**: los esfuerzos de crecimiento aumentan la demanda, pero la capacidad limitada produce un impacto del factor limitante (por ejemplo, demoras de entrega). La inversión en capacidad tiene demoras, la demanda cae por el lazo B2 antes de que llegue la inversión, la necesidad percibida desaparece y el problema vuelve con el próximo pico. (p. 4–5)
- **Necesidad percibida de invertir**: depende del impacto del factor limitante. Si este se alivia porque cae la demanda, la inversión se posterga. (p. 5)

## Estructuras, diagramas y fórmulas
El texto da la estructura en las figuras y la explica verbalmente:
- **Fig. 1, Soluciones que fallan**: B1: Problema (síntoma) →+ Solución rápida →− Problema. R1: Solución rápida →+ (con demora ||) Consecuencia no deseada →+ Problema. (p. 1–2)
- **Fig. 2, Corrimiento de objetivos**: B1: Brecha (Meta − Situación real) →+ Acción correctiva →+ (con demora) Situación real →− Brecha. B2: Brecha →+ Presión para relajar la meta →− Meta →+ Brecha. En Vensim, la meta pasa a ser un stock: `Meta = INTEG(-(Meta - Situacion)/t_relajacion * presion, M0)`, o `Meta = SMOOTH(Situacion, t)` si se ancla en el desempeño histórico (ver figura 2 en p. 3). (p. 2–3)
- **Fig. 3, Escalada**: dos lazos B (cada parte responde a la amenaza) que en conjunto forman un R global. Actividad de A →+ Posición relativa de A respecto de B →+ Amenaza percibida por B →+ Actividad de B →− Posición relativa de A →… (ver figura 3 en p. 4). (p. 3–4)
- **Fig. 4, Crecimiento e inversiones insuficientes**: R1: Esfuerzos de crecimiento →+ Demanda →+ … (crecimiento). B2: Demanda →+ Impacto del factor limitante →− Demanda. B3: Impacto del factor limitante →+ Necesidad percibida de invertir →+ (demora) Inversiones en mayor capacidad →+ (demora) Capacidad →− Impacto del factor limitante. (p. 4–5)
  - En Vensim: `Capacidad = INTEG(capacidad_en_linea - depreciacion, C0)`; `capacidad_en_linea = DELAY3(inversion, t_construccion)`; `Impacto = f(Demanda/Capacidad)` con un lookup; `Demanda` reducida por un lookup del impacto (por ejemplo, la demora de entrega).

## Reglas prácticas y errores comunes
- Ante una "solución" que funcionó rápido, preguntarse qué efecto demorado puede generar (deuda, dependencia, desgaste). (p. 2)
- Cuidar las metas: si se relajan cada vez que cuesta alcanzarlas, el desempeño se degrada. Hay que sostener la meta y darle tiempo a la acción correctiva. (p. 2–3)
- En la escalada, la palanca es un acuerdo entre las partes; la guerra de precios beneficia al consumidor en el corto plazo pero puede quebrar a un competidor. (p. 4)
- En el crecimiento con inversión insuficiente, no esperar a que el factor limitante sea evidente: invertir anticipadamente según la demanda potencial, no la observada, porque la demanda observada ya fue reprimida por el límite. (p. 5)
- Lecturas: Meadows (2008) cap. 5, pp. 111–141; Morecroft (2015) cap. 7, pp. 201–268 (fabricante de equipos de navegación). (p. 5–6)

## Ejemplos y casos del texto
- Préstamo de corto plazo para cubrir problemas de flujo de fondos: Soluciones que fallan. (p. 2)
- Déficit presupuestario público y relajamiento de metas fiscales: Corrimiento de objetivos. (p. 3)
- Carrera armamentista y guerra de descuentos o promociones: Escalada. (p. 4)
- Firma que capta clientes, ve caer la calidad y posterga la expansión: Crecimiento e inversiones insuficientes. (p. 4–5)

## Aplicación a DiagnoSim
- **Soluciones que fallan**: ante la espera larga, agregar sobreturnos (solución rápida). Con demora, aumentan el cansancio de técnicos, los errores, las repeticiones y el ausentismo del personal, lo que genera más demora. Otro caso es pagar horas extra a informantes, que alivia el backlog pero después trae burnout y renuncias.
- **Corrimiento de objetivos**: la meta de "informe en 48 h" se relaja a 72 h y después a 5 días porque contratar informantes tarda. En el modelo, la meta como stock que se ancla en el desempeño real (`SMOOTH`). Alertar si la meta deriva.
- **Escalada**: una guerra de aranceles o descuentos con otra clínica por los convenios con prepagas, o la carrera por equipos (todos compran un resonador de 3T).
- **Crecimiento e inversiones insuficientes**: es el arquetipo central de DiagnoSim. Esfuerzos comerciales o reputación generan demanda de estudios; el factor limitante es la capacidad de los equipos o la dotación (Demanda/Capacidad), que produce demora de turno y de informe; la demanda se va a la competencia (B2); y la necesidad percibida de invertir (equipo o personal) tiene demoras de aprobación, compra, instalación y habilitación. Variables: `Demora de turno = Backlog / Capacidad diaria`; `Fracción de pacientes que aceptan el turno = LOOKUP(Demora de turno)`.
- Test del agente: en cada política simulada, verificar si hay un efecto R demorado (Soluciones que fallan) y si la meta es fija o endógena (Corrimiento de objetivos).

## Ver también
12-arquetipos-parte-II, 09-estructuras-dinamicas-fundamentales, 10-dinamica-burbujas-expansion-colapso, 03-razonamiento-lazo-cerrado-y-abierto
