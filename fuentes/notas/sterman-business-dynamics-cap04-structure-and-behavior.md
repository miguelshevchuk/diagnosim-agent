---
fuente: sterman-business-dynamics-cap04-structure-and-behavior
autor: John D. Sterman
obra: Business Dynamics. Systems Thinking and Modeling for a Complex World (2000)
capitulo: 4 - Structure and Behavior of Dynamic Systems
paginas_pdf: 28 (27 con texto; p. 28 en blanco; libro pp. 107-133)
---
# Estructura y comportamiento de los sistemas dinámicos

## Resumen
El comportamiento de un sistema surge de su estructura: lazos de retroalimentación, stocks y flujos, y no linealidades. Casi toda la dinámica observada se reduce a unos pocos modos: tres fundamentales (crecimiento exponencial por retroalimentación positiva, búsqueda de objetivo por retroalimentación negativa, oscilación por retroalimentación negativa con demoras) y modos compuestos que nacen de su interacción no lineal (crecimiento en S, crecimiento en S con sobrepaso y oscilación, sobrepaso y colapso). También trata equilibrio, aleatoriedad y los tipos de oscilación (amortiguada, ciclo límite, caos). La consecuencia práctica: el patrón observado indica qué tipo de lazo domina, lo que guía la búsqueda de la estructura.

## Conceptos clave
- **La estructura genera el comportamiento**: estructura = lazos, stocks y flujos y no linealidades, que surgen de la interacción entre la estructura física/institucional y los procesos de decisión de los agentes. (p. 1; libro p. 107)
- **Modos fundamentales**: crecimiento exponencial, búsqueda de objetivo, oscilación; modos derivados: crecimiento en S, S con sobrepaso y oscilación, sobrepaso y colapso. (p. 2; fig. 4-1)
- **Crecimiento exponencial**: generado por un lazo positivo (reforzador): cuanto mayor el estado, mayor el aumento neto. Casos típicos: interés compuesto, poblaciones. (p. 2)
- **Tiempo de duplicación constante**: en crecimiento exponencial puro, el tiempo para duplicarse no depende del tamaño. (p. 2-3)
- **Declive autorreforzado**: un lazo positivo también puede amplificar caídas (precios de acciones y confianza). (p. 3)
- **Crecimiento lineal**: raro; exige que no haya retroalimentación del estado al flujo neto. Lo que parece lineal suele ser exponencial visto en un horizonte corto. (p. 3)
- **Tasa absoluta vs. fraccional vs. ratio**: "rate" en modelado es la tasa absoluta de cambio (unidades/tiempo); la tasa fraccional es unidades/unidad/tiempo = 1/tiempo; muchas "tasas" cotidianas son ratios (tasa de desempleo). Hay que nombrar y dimensionar con cuidado: el interés de una tarjeta es 12 %/año, no 12 %. (p. 3, 5)
- **Búsqueda de objetivo**: lazo negativo (balanceador) que compara el estado con un objetivo y aplica una acción correctiva proporcional a la discrepancia; contrarresta perturbaciones. (p. 5-6; fig. 4-4)
- **Objetivos explícitos o implícitos**: pueden ser decisiones (inventario deseado) o fijados por procesos físicos o fisiológicos (temperatura ambiente, horas de sueño). (p. 6)
- **Ajuste gradual**: brechas grandes producen respuestas grandes y brechas chicas respuestas chicas; si la relación es lineal, el resultado es decaimiento exponencial caracterizado por su vida media (tiempo en eliminar la mitad de la brecha). (p. 6)
- **Oscilación**: lazo negativo con demoras significativas; las correcciones siguen después de alcanzar el objetivo, el sistema se pasa, revierte, se queda corto, etc. (p. 8; fig. 4-6)
- **Tres lugares de demora en un lazo negativo**: medición/reporte/percepción del estado; administración y toma de decisión; acción (entre la decisión y su efecto). Basta una demora suficientemente larga en uno de ellos para que haya oscilación. (p. 8-9)
- **Irregularidad de los ciclos reales**: los sistemas sociales y biológicos tienen muchos acoplamientos y reciben perturbaciones constantes, así que sus ciclos no son regulares como un péndulo. (p. 9)
- **Heurística estructura-comportamiento (process point)**: si se observa crecimiento exponencial, domina al menos un lazo positivo; si hay oscilación, hay un lazo negativo importante con demoras; etc. Sirve para orientar la conversación con el cliente; los datos o la simulación deciden qué lazos están activos y con qué fuerza. (p. 10-11)
- **Estructura latente**: también hay que buscar lazos que todavía no dejaron huella en los datos pero pueden volverse dominantes (p. ej. límites al crecimiento futuros). Tras identificar lazos positivos, preguntar qué lazos negativos podrían frenar el crecimiento. (p. 11)
- **Capacidad de carga**: cantidad de "población" que el entorno puede sostener según recursos disponibles y requerimientos; al acercarse, la adecuación de recursos cae y con ella la tasa fraccional neta de crecimiento. El recurso más restrictivo domina. (p. 12-13)
- **Capacidad de carga endógena**: en general no es constante; la población y la organización la modifican (tecnología, normas, agotamiento); debe modelarse como parte del sistema. (p. 13)
- **Condiciones del crecimiento en S**: (1) los lazos negativos no tienen demoras significativas; (2) la capacidad de carga es fija (no se consume). (p. 13-14)
- **Interacción no lineal y cambio de dominancia**: al principio domina el lazo positivo; a medida que crece el estado, los negativos se fortalecen. El punto de inflexión marca el cambio de dominancia de lazos: allí una unidad más reduce la tasa fraccional más de lo que suma al motor del crecimiento. (p. 15)
- **Crecimiento en S con sobrepaso y oscilación**: cuando los lazos limitantes tienen demoras, el estado supera la capacidad de carga y oscila alrededor de ella. (p. 15; fig. 4-10)
- **Sobrepaso y colapso**: cuando la población consume o erosiona su capacidad de carga, aparece un segundo lazo negativo; la población alcanza un pico cuando la erosión es máxima, la capacidad sigue cayendo y la población declina. Si el recurso es no renovable, el equilibrio es la extinción; si se regenera, puede haber un equilibrio positivo. (p. 17, 19; fig. 4-12)
- **Equilibrio (estasis)**: constancia por cambios demasiado lentos respecto del horizonte, o por lazos negativos muy fuertes (búsqueda de objetivo muy efectiva). (p. 21)
- **Aleatoriedad**: casi siempre mide nuestra ignorancia de las reglas de decisión de los actores, no una propiedad del sistema; con más modelado parte del "ruido" se explica. (p. 21-22)
- **Ruido**: perturbaciones aleatorias continuas que pueden excitar modos latentes (un péndulo perturbado sigue oscilando cerca de su frecuencia natural), sacar al sistema de óptimos locales y contribuir a la dependencia de la trayectoria. Se modela como variación alrededor del promedio o mediante heterogeneidad de agentes. (p. 22)
- **Caos (sentido técnico)**: término preciso de la teoría dinámica, diluido por la moda gerencial. (p. 23)
- **Oscilación amortiguada / estabilidad local**: tras una perturbación única, las fluctuaciones se extinguen y vuelve al mismo equilibrio; "local" porque solo vale para perturbaciones chicas frente a las no linealidades. (p. 23)
- **Espacio de estados**: espacio definido por las variables de estado; la trayectoria del sistema es una curva en él (péndulo: posición y momento). (p. 23)
- **Ciclo económico como oscilación amortiguada excitada por ruido**: lazos de control de inventarios con demoras de contratación y abastecimiento. (p. 23-24)
- **Inestabilidad local y estabilidad global**: un equilibrio puede ser localmente inestable (bola en la cima), pero todo sistema real es globalmente acotado porque los lazos negativos terminan limitando la huida. (p. 24)
- **Ciclo límite**: oscilación cuyo equilibrio es localmente inestable; la amplitud crece hasta que las no linealidades la limitan; en régimen sigue una órbita cerrada (atractor). Necesita energía externa. Ejemplos: latido, respiración, ritmos circadianos, ciclos predador-presa, ondas largas. (p. 25-26)
- **Caos**: oscilación determinista, acotada, irregular, que nunca se repite (atractor extraño); solo en sistemas no lineales; tiene dependencia sensible a condiciones iniciales, lo que acorta el horizonte de predicción aun con modelo perfecto, y alargarlo cuesta exponencialmente. (p. 26)
- **Misma estructura, distinto comportamiento**: en el Juego de la Cerveza la oscilación amortiguada, el ciclo límite y el caos salen de la misma estructura y reglas; solo cambian los parámetros (inventario deseado, agresividad de la corrección). (p. 27)

## Estructuras, diagramas y fórmulas
- **Fig. 4-2 Crecimiento exponencial**: Estado del sistema →(+) Tasa de aumento neto →(+) Estado; lazo R. Vensim: Estado = INTEG(Aumento neto, inicial); Aumento neto = Tasa fraccional × Estado. Tiempo de duplicación ≈ 0,7 / tasa fraccional (regla del 70; derivación en cap. 8). (p. 2-3)
- **Definición de polaridad en la fig. 4-2**: un vínculo + significa que un aumento de la causa lleva al efecto por encima de lo que habría sido; − por debajo. R = lazo reforzador, B = balanceador. (p. 3)
- **Unidades**: flujo en unidades/tiempo; tasa fraccional en 1/tiempo. (p. 5)
- **Fig. 4-4 Búsqueda de objetivo**: Objetivo (estado deseado) →(+) Discrepancia; Estado →(−) Discrepancia; Discrepancia →(+) Acción correctiva →(+) Estado; lazo B. Vensim (ajuste lineal): Acción correctiva = (Objetivo − Estado) / Tiempo de ajuste; Estado = INTEG(Acción correctiva, inicial). Vida media de la brecha ≈ 0,7 × tiempo de ajuste. (p. 5-6)
- **Fig. 4-6 Oscilación**: mismo lazo B con demoras en (a) medición/percepción, (b) decisión administrativa, (c) acción. Vensim: Estado percibido = SMOOTH(Estado, tiempo de percepción) o DELAY1/DELAY3 en la acción (p. ej. Acción efectiva = DELAY3(Acción decidida, demora)). (p. 8)
- **Fig. 4-8 Crecimiento en S**: lazo R (Estado → Aumento neto → Estado) y lazo B (Estado →(−) Adecuación de recursos →(+) Tasa fraccional de aumento neto →(+) Aumento neto); Capacidad de carga →(+) Adecuación de recursos. Vensim: Tasa fraccional = Tasa máxima × Efecto de adecuación (lookup decreciente de Estado/Capacidad), sin demoras. (p. 12)
- **Fig. 4-10 S con sobrepaso**: igual que 4-8 pero con demora en el lazo B (p. ej. Adecuación percibida = SMOOTH o DELAY sobre la adecuación real). (p. 15)
- **Fig. 4-12 Sobrepaso y colapso**: se agrega Estado →(+) Consumo/erosión de capacidad de carga →(−) Capacidad de carga, un segundo lazo B. Vensim: Capacidad = INTEG(Regeneración − Erosión, inicial); Erosión = Estado × erosión per cápita; sin Regeneración el equilibrio es cero. (p. 17)
- **Figs. 4-15 a 4-17**: Juego de la Cerveza; pedidos de fábrica con oscilación amortiguada (~70 semanas para volver al equilibrio; no linealidad: los pedidos no pueden ser negativos, semanas 30-45), ciclo límite (serie temporal y gráfico de fase pedidos vs. inventario neto, órbita cerrada) y caos (amplitud 0-50 u/sem, período medio ~20 semanas, órbita que no se cierra). En Vensim, la restricción de no negatividad: Pedidos = MAX(0, ...). (p. 24-27)
- **Fig. 4-13**: ejemplos de sobrepaso y colapso (texto ilegible en el PDF); ver figura 4-13 en p. 18.

## Reglas prácticas y errores comunes
- Leer el patrón para hipotetizar la estructura: crecimiento → buscar lazos R; meseta suave → lazo B sin demoras; oscilación → lazo B con demoras y preguntar por demoras de percepción, decisión y respuesta. (p. 10-11, 27)
- No confiar solo en la historia: buscar lazos latentes que pueden dominar en el futuro, y preguntar siempre qué límites frenarán el crecimiento aunque no haya señales en los datos. (p. 11, 27)
- Ninguna cantidad real crece para siempre. (p. 11-12)
- Distinguir tasas absolutas, fraccionales y ratios; elegir nombres que eviten confusión y verificar unidades. (p. 5)
- No esperar ciclos perfectamente regulares en sistemas sociales. (p. 9)
- No asumir que la capacidad de carga es constante: modelar los recursos que la determinan como endógenos. (p. 13)
- "Aleatorio" suele significar "no conozco la regla de decisión"; no usar el ruido como excusa para no modelar estructura. (p. 22)
- Usar "caos" solo en su sentido técnico. (p. 23)
- Cambiar parámetros de una regla de decisión puede cambiar cualitativamente el comportamiento (amortiguado → ciclo límite → caos); hacer análisis de sensibilidad. (p. 27)
- Ejercicios del texto: identificar lazos R y límites en los ejemplos de crecimiento; estado, objetivo y acción en los de búsqueda de objetivo; lazos y demoras en las oscilaciones; límites y demoras en ciudades y aluminio. (p. 11-12, 16)

## Ejemplos y casos del texto
- Interés compuesto y poblaciones: crecimiento exponencial. (p. 2)
- PBI real de EE.UU., población carcelaria, población mundial, rendimiento de microprocesadores: exponenciales con tiempos de duplicación de ~2 a ~80 años. (p. 4; fig. 4-3)
- Hambre-comer, sueño, inventario-producción, café que se enfría: lazos negativos con objetivo. (p. 6)
- Defectos en fabricación de obleas con TQM, factor de carga de plantas nucleares finlandesas, participación de la TV en publicidad, muertes por milla en autos: búsqueda de objetivo. (p. 6-7; fig. 4-5)
- Ciclo económico (PBI sin tendencia, utilización de capacidad, desempleo) y onda larga de Kondratiev (~60 años): oscilación. (p. 9-10; fig. 4-7)
- Girasoles, TV por cable, adopción del marcapasos por médicos: crecimiento en S. (p. 14-15; fig. 4-9)
- Población de Londres y producción de aluminio: S con sobrepaso y oscilación. (p. 16; fig. 4-11)
- Ciervos que sobrepastorean, levadura en el vino: sobrepaso y colapso. (p. 14, 17)
- Pesquería de abadejo de Georges Bank, energía nuclear, Atari (saturación del mercado, ventas de US$2.000 M a 100 M), burbuja de la plata: sobrepaso y colapso. (p. 19)
- Isla de Pascua: deforestación, erosión, pérdida de capacidad de carga, pico de 6.000-10.000 habitantes hacia 1600 y colapso. (p. 19-21; fig. 4-14)
- Estar de pie sobre el suelo: equilibrio por lazo negativo muy fuerte. (p. 21)
- Péndulo con fricción y perturbaciones: oscilación amortiguada excitada por ruido. (p. 22-23)
- Juego de la Cerveza: misma estructura que genera amortiguación, ciclo límite y caos según parámetros. (p. 24-27)
- Latido, respiración, ritmos circadianos, cigarras de 17 años: ciclos límite. (p. 25)

## Aplicación a DiagnoSim
- **Crecimiento (R)**: reputación de la clínica → derivaciones → pacientes atendidos → más reputación (boca en boca de médicos derivantes). En Vensim: Derivaciones = Pacientes atendidos × fracción de recomendación. También declive autorreforzado: demora larga → pérdida de derivantes → menos ingresos → menos inversión en equipos/personal → más demora.
- **Búsqueda de objetivo (B)**: backlog de informes vs. objetivo de tiempo de entrega (p. ej. 48 h) → asignación de horas de informante; lista de espera de turnos vs. objetivo de días hasta turno → apertura de turnos adicionales. Formulación: Horas extra deseadas = (Backlog − Backlog objetivo)/Tiempo de ajuste, con MAX(0, ...). La vida media del backlog ≈ 0,7 × tiempo de ajuste.
- **Oscilación**: aparece cuando la clínica decide contratar técnicos o médicos según la espera percibida, con demoras de percepción (reportes mensuales: SMOOTH), decisión (aprobación de presupuesto) y acción (búsqueda y capacitación: DELAY3 de 2-4 meses). Resultado típico: sobrecontratación cuando la espera ya bajó, luego recorte. Si DiagnoSim ve oscilación en la espera, debe buscar esas tres demoras.
- **Crecimiento en S**: adopción de una nueva modalidad (p. ej. RM de 3T) por médicos derivantes, limitada por la población potencial; o crecimiento de demanda limitado por capacidad de equipos (Capacidad de carga = equipos × horas × estudios/hora). Lookup: Efecto de la espera sobre derivaciones.
- **S con sobrepaso**: si la demanda reacciona a la espera con demora (los derivantes perciben la saturación tarde), la agenda se sobrecarga por encima de la capacidad y oscila.
- **Sobrepaso y colapso**: sobrecarga sostenida que erosiona un recurso: horas extra → burnout y rotación de técnicos/informantes (la "capacidad de carga" se consume); uso intensivo de equipos sin mantenimiento → fallas y tiempo fuera de servicio. Modelar Personal capacitado o Equipo operativo como stocks con erosión dependiente de la carga.
- **Heurística para el agente**: al recibir un modo de referencia, DiagnoSim debería clasificarlo (exponencial, meta, oscilación, S, S con sobrepaso, colapso) y proponer la estructura mínima correspondiente, y luego preguntar por lazos latentes (p. ej. "¿qué pasa con el ausentismo si la espera se duplica?").
- **Aleatoriedad**: el ausentismo y la llegada de urgencias no son "ruido puro": dependen de la espera, recordatorios, día de la semana. Lo no explicado puede modelarse con RANDOM NORMAL o PINK NOISE sobre la tasa media para excitar modos latentes y testear robustez.
- **Unidades**: diferenciar tasa de ausentismo (fracción, adimensional) de ausencias (pacientes/día) y de tasa fraccional de egreso (1/día).

## Ver también
- sterman-business-dynamics-cap03 (modos de referencia, horizonte)
- sterman-business-dynamics-cap05-guidelines-causal-loop-diagrams (notación de polaridad y demoras)
- sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows, sterman-business-dynamics-cap08-closing-the-loop (formulación matemática, tiempos de duplicación y vida media)
- 09-estructuras-dinamicas-fundamentales, 10-dinamica-burbujas-expansion-colapso, 11-estructuras-dinamicas-recurrentes
- kim-systems-archetypes, 12-arquetipos-parte-II (límites al crecimiento)
- meadows-2009-thinking-in-systems-cap01-02
