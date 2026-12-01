---
fuente: 05-lazos-causales
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa)
capitulo: Módulo 5 — Lazos causales
paginas_pdf: 8
---
# Lazos (relaciones) causales: polaridad, demoras y concatenación

## Resumen
Presenta el ladrillo básico de los diagramas causales: la relación causa-efecto entre dos variables, con una flecha que indica el sentido y un signo que indica la polaridad. Introduce la marca de demora, la idea de que una variable suele estar influida por varias causas a la vez (y que hace falta información cuantitativa para saber cuál domina), el procedimiento para asignar polaridad "ceteris paribus" y la regla de los signos para cadenas de relaciones.

## Conceptos clave
- **Relación causal (causa-efecto, de causalidad)**: vínculo entre una acción o variable y un resultado, implícito en nuestros modelos mentales. (p. 1)
- **Lazo causal (en la terminología del módulo)**: representación gráfica de una relación causal con una flecha que va de la causa al efecto. Indica que hay relación y cuál es su sentido. (p. 1)
- **Definición formal**: A es causal de B si hay un vínculo biunívoco y unidireccional por el cual A influye sobre el comportamiento de B. (p. 3)
- **Polaridad positiva (relación directa, "+")**: B varía en el mismo sentido que A (más pastel, más peso; menos pastel, menos peso). (p. 2–3)
- **Polaridad negativa (relación inversa, "−")**: B varía en sentido opuesto a A (más horas de estudio, menos probabilidad de desaprobar). (p. 2–3)
- **Demora**: tiempo entre el estímulo y el efecto. Se marca con dos rayas paralelas cortas que cruzan la flecha (por ejemplo, Publicidad → Ventas). (p. 3)
- **Importancia de las demoras**: sobreestimarlas o subestimarlas lleva a correcciones equivocadas que pueden hacer más daño. (p. 3–4)
- **Relaciones causales concurrentes**: una variable recibe varias influencias simultáneas y su comportamiento es la resultante de todas. Para saber cuál pesa más hace falta información cuantitativa. (p. 4–5)
- **Determinación de polaridad (ceteris paribus)**: se evalúa de a pares, suponiendo constantes las demás variables e ignorando los caminos indirectos. (p. 5)
- **La polaridad no predice el resultado neto**: que A→B sea "+" no garantiza que B suba cuando sube A, porque hay otros caminos y otras causas. (p. 6)
- **Regla de los signos (cadena concatenada)**: si la cantidad de relaciones negativas es cero o par, la cadena es positiva; si es impar, es negativa. (p. 6)

## Estructuras, diagramas y fórmulas
- **Fig. 1–2**: Porciones de pastel →(+) Peso corporal. (p. 1–2)
- **Fig. 3**: Horas de estudio →(−) Probabilidad de desaprobar. (p. 2)
- **Fig. 4**: convención gráfica de los signos de polaridad en la punta de la flecha. (p. 3)
- **Fig. 5**: Publicidad →(+, con demora ||) Ventas. En Vensim, una demora material se puede escribir con `DELAY3(entrada, tiempo de demora)` o `DELAY1`, y una de percepción o información con `SMOOTH(entrada, tiempo)`. (p. 3)
- **Fig. 6**: varias causas sobre la Probabilidad de desaprobar: horas de estudio (−), calidad del estudio (−), nerviosismo (+), severidad del docente (+), entre otras (ver figura 6 en p. 4). Estudiar toda la noche puede perjudicar por el cansancio. (p. 4)
- **Fig. 7–8**: A →(+) B directo; camino largo A →(−) E →(−) C →(−) D →(+) B. Tiene tres relaciones negativas (impar), así que el camino indirecto es negativo. El efecto neto sobre B depende de la fuerza relativa de ambos caminos. (p. 5–6)
- Formalmente, la polaridad de un vínculo equivale al signo de la derivada parcial ∂B/∂A con el resto constante. (Interpretación coherente con el procedimiento de p. 5.)

## Reglas prácticas y errores comunes
- Asignar siempre la polaridad de a pares y con las demás variables fijas; no razonar con el "efecto total". (p. 5)
- Indicar las demoras importantes en el diagrama: cambian el diagnóstico y el timing de las políticas. (p. 3–4)
- No confiar en una sola relación causal para predecir; con varias influencias concurrentes, cuantificar. (p. 4–5)
- Para la polaridad de una cadena, contar las relaciones negativas (regla de los signos). (p. 6)
- Profundizar en Sterman (2000) cap. 5, pp. 137–141 (o 137–159), Morecroft (2015) cap. 2, pp. 55–58, y el glosario de Yearworth (2014). (p. 5, 7)

## Ejemplos y casos del texto
- Pastel y peso: polaridad positiva. (p. 1–2)
- Estudio y desaprobar: polaridad negativa. (p. 2)
- Publicidad y ventas con demora: notación de la demora. (p. 3)
- Factores del examen (calidad del estudio, nervios, severidad del docente): causas concurrentes. (p. 4)
- Red abstracta A–E (Fig. 7–8): procedimiento de polaridad y regla de los signos. (p. 5–6)

## Aplicación a DiagnoSim
- Polaridades típicas (cada una de a pares):
  - Turnos otorgados →+ Pacientes en sala de espera
  - Técnicos en turno →− Tiempo de espera
  - Ausentismo de pacientes →− Estudios realizados
  - Sobreturnos →+ Ausentismo efectivo (si se sobreagenda) y →+ Espera
  - Informes pendientes →+ Demora de entrega
  - Médicos informantes →− Demora de informe
  - Demora de entrega →− Satisfacción del derivante →+ Derivaciones
- Demoras a marcar (||) y sus equivalentes en Vensim:
  - Contratar o capacitar un técnico o informante (meses): `DELAY3` o un stock de "en entrenamiento"
  - Reputación → derivaciones (semanas a meses): `SMOOTH`
  - Instalación de un nuevo equipo (meses)
  - Llegada de pacientes agendados (días según la anticipación del turno)
- Concurrencia: el Tiempo de espera en sala depende a la vez de llegadas, puntualidad, capacidad de equipos, técnicos, admisión y urgencias que se intercalan. Ahí el agente debe pedir datos o tablas para ponderar.
- Test de polaridad del agente: para cada flecha propuesta, preguntar "si sube X y nada más cambia, ¿Y sube o baja?". Verificar la polaridad de los caminos largos con la regla de los signos.

## Ver también
06-retroalimentacion, 07-lazos-cerrados, 08-mapas-de-lazos-causales, 03-razonamiento-lazo-cerrado-y-abierto
