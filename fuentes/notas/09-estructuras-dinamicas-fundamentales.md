---
fuente: 09-estructuras-dinamicas-fundamentales
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras adaptadas de Sterman, *Business Dynamics*, cap. 4, pp. 109–121)
capitulo: Módulo 9 — Estructuras dinámicas fundamentales
paginas_pdf: 7
---
# Estructuras dinámicas fundamentales (modos de comportamiento)

## Resumen
Vincula la forma de las curvas en el tiempo con la estructura que las genera. Presenta cinco modos: crecimiento exponencial (lazo R dominante), búsqueda de objetivo (lazo B dominante), oscilación (lazo B con demoras), crecimiento en S (un R y un B, con cambio de dominancia en el punto de inflexión) y crecimiento en S con sobreimpulso (un R y un B con demoras en el B). La idea central es que la "silueta" de una serie temporal permite inferir qué estructura de lazos domina.

## Conceptos clave
- **Estructura → comportamiento**: cada forma de curva responde a una estructura dinámica subyacente. Una exponencial indica un R dominante; una asintótica, un B dominante. (p. 1)
- **Crecimiento exponencial**: el estado del sistema genera un efecto proporcional (una tasa aplicada al valor actual) que se le suma y agranda el ciclo siguiente. Siempre hay un R dominante y nunca sigue indefinidamente. (p. 1–2)
- **Ejemplos de exponencial**: contagios de COVID-19 al inicio, escalada de conflicto, corrida bancaria, burbuja especulativa, adicción. (p. 1–2)
- **Búsqueda de objetivo (goal seeking)**: la curva no perfora cierto nivel; ante una perturbación, una cadena causal devuelve la variable al equilibrio. Hay un B dominante. (p. 2)
- **Límite al crecimiento**: detrás de todo B dominante hay un límite (por ejemplo, la cantidad de clientes que el personal puede atender con una tasa de errores aceptable). (p. 3)
- **Oscilación**: B dominante con demoras en una o varias relaciones. Las correcciones llegan a destiempo y hay sobreimpulsos sucesivos alrededor de la meta. Basta una demora para dispararla. (p. 3–4)
- **Fuentes de demora en la oscilación**: medición y reporte de la discrepancia, toma de decisiones o ejecución. (p. 4)
- **Crecimiento en S (sigmoide/logístico)**: R y B simultáneos. Al principio domina el R (la capacidad de carga está lejos y es irrelevante); en el **punto de inflexión** el B toma el control, la tasa de crecimiento se desacelera y el estado converge a la capacidad de carga. (p. 4–5)
- **Capacidad de carga (carrying capacity)**: nivel máximo que el entorno soporta y que activa el lazo B. (p. 5–6)
- **S con sobreimpulso (overshoot)**: como la S, pero con demoras en el lazo B. El estado sigue creciendo después de alcanzar la capacidad porque la información todavía no llegó, y después oscila o retrocede. (p. 5–6)
- **Dominancia de lazos**: el comportamiento lo determina el lazo que domina en cada momento, y la dominancia puede cambiar con el tiempo. (p. 5)

## Estructuras, diagramas y fórmulas
El texto muestra figuras adaptadas de Sterman sin describirlas en detalle (ver figuras 2–6 en p. 2–6). Formulaciones estándar coherentes con ellas:
- **Fig. 2, exponencial (Sterman p. 109)**: Estado →+ Tasa de aumento neto →+ Estado (R). `Estado = INTEG(tasa_neta, E0)`; `tasa_neta = Estado * fraccion_crecimiento`. El tiempo de duplicación es ≈ 0,7/g (regla del 70). (p. 2)
- **Fig. 3, búsqueda de objetivo (p. 111)**: Estado deseado y Estado → Discrepancia (+ desde la meta, − desde el estado) →+ Acción correctiva →+ Estado (B). `Estado = INTEG(accion, E0)`; `accion = (Meta - Estado) / tiempo_ajuste`. La aproximación es asintótica (exponencial negativa); la vida media es ≈ 0,7·τ. (p. 2–3)
- **Fig. 4, oscilación (p. 114)**: igual a la búsqueda de objetivo, con demoras (||) en la percepción del estado, en la decisión o en la acción. En Vensim, `estado_percibido = SMOOTH(Estado, t_percepcion)` o `accion_efectiva = DELAY3(accion, t_demora)`, y la discrepancia se calcula sobre el estado percibido. (p. 3–4)
- **Fig. 5, S (p. 118)**: R (Estado → Tasa neta → Estado) y B (Estado → Adecuación de recursos = Estado/Capacidad de carga →− Fracción de crecimiento neto →+ Tasa neta). Formulación logística: `tasa_neta = g * Estado * (1 - Estado/Capacidad)`, o con un lookup de la fracción en función de Estado/Capacidad. (p. 4–5)
- **Fig. 6, S con sobreimpulso (p. 121)**: igual a la S, pero el B tiene demoras. Por ejemplo, la restricción de capacidad se percibe con `SMOOTH(Estado/Capacidad, t)`, o la capacidad responde con demora. Resultado: el estado supera la capacidad y oscila alrededor de ella. (p. 5–6)
- Lectura de curvas: un punto de inflexión indica cambio de dominancia de R a B; un sobrepaso del límite indica demora en el lazo B; las oscilaciones sostenidas indican un B con demoras.

## Reglas prácticas y errores comunes
- Para diagnosticar, mirar la forma de la serie temporal e inferir la estructura dominante. (p. 1)
- Ningún exponencial es eterno: buscar el lazo B o el límite que lo frenará. (p. 2)
- Si una variable oscila, buscar demoras en la medición o el reporte, la decisión o la ejecución. (p. 4)
- Un comportamiento inicial exponencial no distingue una exponencial pura de una S. El límite aparece recién en el punto de inflexión. (p. 5)
- Lectura: Sterman (2000) cap. 4, pp. 107–122. (p. 6)

## Ejemplos y casos del texto
- COVID-19 en América Latina, primeros 60 días (BBC): crecimiento exponencial (ver figura 1 en p. 1).
- Firma de servicios con una relación ideal clientes/empleados de soporte: búsqueda de objetivo por presión, errores y calidad. (p. 2–3)
- Ciclos económicos y precios de commodities: oscilación por demoras. (p. 4)

## Aplicación a DiagnoSim
- **Exponencial**: el crecimiento de derivaciones por boca a boca al abrir una nueva sede, o un deterioro exponencial por burnout y renuncias.
- **Búsqueda de objetivo**: el backlog de turnos tiende a la demora objetivo cuando la gerencia ajusta las franjas: `ajuste_capacidad = (Backlog_deseado - Backlog)/t_ajuste`. Lo mismo para la dotación de técnicos frente a la deseada.
- **Oscilación**: si la gerencia mira la demora de informes con un reporte mensual (`SMOOTH` de 30 días) y contratar informantes demora de 2 a 3 meses (`DELAY3`), se esperan ciclos de sobredotación y faltante (y en la cola de informes).
- **Curva S**: la adopción de una nueva modalidad (por ejemplo, RM de 3T o un nuevo estudio) crece hasta saturar la capacidad de equipos y horarios. Esa capacidad de carga es estudios/día = equipos × horas × estudios por hora.
- **S con sobreimpulso**: la clínica acepta convenios o turnos por encima de la capacidad porque la demora se percibe tarde, la espera se dispara y después se pierden pacientes. Es la señal de demoras en el lazo B de capacidad.
- Test para el agente: dada una serie histórica (por ejemplo, la espera mensual), clasificar el modo y proponer la estructura mínima que lo reproduce.

## Ver también
07-lazos-cerrados, 10-dinamica-burbujas-expansion-colapso, 11-estructuras-dinamicas-recurrentes, 06-retroalimentacion
