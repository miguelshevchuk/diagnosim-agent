---
fuente: sterman-business-dynamics-cap05-guidelines-causal-loop-diagrams
autor: John D. Sterman
obra: Business Dynamics. Systems Thinking and Modeling for a Complex World (2000)
capitulo: 5 - Causal Loop Diagrams (extracto: fin de 5.1, sección 5.2 completa e inicio de 5.3)
paginas_pdf: 18 (17 con texto; p. 18 en blanco; libro pp. 141-157)
---
# Pautas para diagramas de lazos causales

## Resumen
Extracto del capítulo 5 que presenta las reglas para construir diagramas causales (CLD) correctos y comunicables: usar solo relaciones causales (no correlaciones), rotular la polaridad de cada vínculo y de cada lazo, determinar la polaridad trazando el efecto de un cambio, dar nombre a los lazos, marcar demoras, elegir bien los nombres de variables, cuidar el diseño gráfico y el nivel de agregación, no poner todo en un diagrama, explicitar los objetivos de los lazos negativos y distinguir condiciones reales de percibidas. Cierra con el uso de entrevistas como fuente para construir diagramas. El extracto empieza a mitad de la sección 5.1 (falta la Tabla 5-1 y la Fig. 5-1, que se mencionan).

## Conceptos clave
- **Notación s/o vs. +/−**: algunos autores rotulan "s" (mismo sentido) y "o" (sentido opuesto). Sterman la rechaza: el vínculo es un enunciado condicional ("si X sube, Y queda más alto de lo que habría estado"), no que ambas se muevan juntas; Y puede bajar aunque X suba por otras causas; y no vale para relaciones stock-flujo (menos nacimientos no reduce la población). Usar + y −. (p. 1; libro p. 141)
- **Polaridad positiva/negativa (Tabla 5-1, referida)**: + : si X aumenta, Y será siempre mayor de lo que habría sido; − : menor de lo que habría sido. (p. 1)
- **Causalidad, no correlación**: cada flecha debe representar una relación que se cree causal. Las correlaciones reflejan comportamiento pasado, no estructura, y pueden romperse cuando cambian las condiciones, se activan lazos dormidos o se prueban políticas nuevas; deben emerger de la simulación, no incluirse. (p. 1-2)
- **Rotular polaridad de vínculos y lazos**: todo vínculo lleva + o −; los lazos importantes llevan identificador R (reforzador, positivo) o B (balanceador, negativo), con el sentido de giro del identificador coincidiendo con el del lazo. (p. 2-3; fig. 5-3)
- **Método rápido (contar negativos)**: número par de vínculos negativos → lazo positivo; impar → negativo. Funciona, pero es fácil contar mal o haber rotulado mal un vínculo. (p. 4)
- **Método correcto (trazar el cambio)**: suponer un pequeño cambio en una variable y seguirlo alrededor del lazo; si vuelve reforzando el cambio original es R, si se opone es B. Da igual por qué variable empezar o si se supone aumento o disminución. Revela errores y ayuda a entender el mecanismo. (p. 4)
- **Ganancia de lazo abierto**: polaridad del lazo = signo de la derivada de la variable de salida respecto de la de entrada al "abrir" el lazo en un punto; por la regla de la cadena es el producto de los signos de cada vínculo. Ganancia 2: el cambio se duplica por vuelta; −0,5: se opone con la mitad de fuerza. (p. 5-6)
- **Polaridad inequívoca**: si un vínculo parece poder ser + o − según las condiciones, casi siempre hay más de un camino causal; hay que desdoblarlos. La fuerza relativa (p. ej. elasticidad) decide cuál domina, y cada camino puede tener demoras distintas. (p. 6-7; fig. 5-7)
- **Nombrar y numerar lazos**: R1, R2, B1, B2… y un nombre memorable (idealmente propuesto por el grupo cliente) que funcione como abreviatura del mecanismo. (p. 8)
- **Demoras en vínculos**: las demoras dan inercia, crean oscilaciones y generan trade-offs entre corto y largo plazo; marcar las importantes para la hipótesis o significativas respecto del horizonte. Toda demora implica un stock y flujo, que a veces conviene mostrar explícitamente. (p. 10; fig. 5-10)
- **Peor antes que mejor (worse-before-better)**: cuando la respuesta de largo plazo tiene demoras largas, el efecto inicial de una política puede ser el contrario al final. (p. 10-12)
- **Nombres de variables como sustantivos**: las acciones las expresan las flechas; un verbo ("los costos suben") presupone una dirección de comportamiento. El CLD muestra estructura, no lo que pasó. (p. 12; fig. 5-12)
- **Nombres con sentido de dirección claro**: debe quedar claro qué significa que la variable aumente ("elogios del jefe" en vez de "feedback del jefe"; "moral" en vez de "actitud mental"). (p. 12-13; fig. 5-13)
- **Sentido normal positivo**: preferir nombres positivos y evitar prefijos de negación (no-, in-, des-): "ganancia" en vez de "pérdidas", "felicidad" en vez de "infelicidad". (p. 13; fig. 5-14)
- **Nivel de agregación**: el CLD comunica la estructura central de la hipótesis, no las ecuaciones; demasiado detalle oculta los lazos, demasiado poco impide juzgar la lógica. Si un vínculo no se entiende, explicitar variables intermedias; una vez aclarado, se puede volver a "agrupar" (chunking). (p. 14; fig. 5-15)
- **Límite de la memoria de corto plazo**: unas 7 ± 2 unidades de información; no presentar todo en un diagrama gigante. Construir por etapas: un diagrama por lazo importante, luego una vista agregada. (p. 14-15)
- **Objetivos explícitos en lazos negativos**: todo lazo B compara estado y objetivo; mostrar el objetivo invita a preguntar cómo se forma (decisión gerencial, benchmarking, clientes, desempeño pasado). Los objetivos suelen ser endógenos y variables. Excepción: procesos de decaimiento con meta cero (muertes, depreciación), cuyo objetivo no se dibuja. (p. 15-16; fig. 5-16)
- **Real vs. percibido**: separar el estado real de su percepción por los actores; entre ambos hay demoras de medición y reporte, ruido, error y sesgos (filtrado por subordinados, muestra no representativa). (p. 16-17; fig. 5-17)
- **Entrevistas como datos**: las semiestructuradas son las más efectivas; las encuestas rara vez alcanzan. Nunca son suficientes solas: cada actor tiene una visión local y parcial, mezclan procesos de decisión, política interna, atribuciones y teorías, y la gente puede inventar justificaciones. Entrevistar a todos los actores relevantes en varios niveles, también externos, y triangular fuentes. (p. 17)

## Estructuras, diagramas y fórmulas
- **Fig. 5-2**: incorrecto: Ventas de helado →(+) Tasa de homicidios; correcto: Temperatura media →(+) Ventas de helado y Temperatura media →(+) Homicidios (causa común). (p. 2)
- **Fig. 5-3**: Base de clientes con lazo R (Base de clientes →(+) Ventas por boca en boca →(+) Base de clientes) y lazo B (Base de clientes →(+) Tasa de pérdida de clientes →(−) Base de clientes). En Vensim: Base de clientes = INTEG(Ventas boca en boca − Pérdida, inicial); Pérdida = Base / Vida media del cliente. (p. 3-4)
- **Fig. 5-4 (ejercicio)**: Calidad, Precio, Demora de entrega y Funcionalidad → Atractivo del producto; asignar polaridades (precio y demora negativos) y cerrar lazos vía demanda. (p. 3)
- **Fig. 5-5 (ejercicio)**: lazos de ganancias y competidores, participación de mercado-producción acumulada-costos unitarios-precio (curva de aprendizaje), presión ambiental y limpieza, retiros bancarios y solvencia percibida (corrida bancaria). Ver figura 5-5 en p. 5.
- **Ecuación 5-1 y 5-3**: Polaridad del lazo = SGN(∂x₁ᴼ/∂x₁ᴵ) = SGN(∂x₁ᴵ/∂xₙ)·SGN(∂xₙ/∂xₙ₋₁)·…·SGN(∂x₂/∂x₁ᴼ); si la ganancia es 0 no hay lazo. (p. 5-6; fig. 5-6)
- **Fig. 5-7**: incorrecto: Precio →(±) Ingresos; correcto: Precio →(+) Ingresos (por unidad) y Precio →(−) Ventas →(+) Ingresos. Ingresos = Precio × Ventas. Demora larga en Precio→Ventas, casi nula en Precio→Ingresos. (p. 6-7)
- **Fig. 5-8 (ejercicio)**: Desempeño requerido →(+) Brecha de desempeño; Desempeño real →(−) Brecha; Brecha → Motivación con polaridad en disputa; se resuelve con dos caminos (brecha → esfuerzo, +; brecha → frustración, − sobre motivación) y cerrando lazos motivación→desempeño y desempeño→objetivo. (p. 7-8)
- **Fig. 5-9 (proyecto de ingeniería)**: Trabajo restante vs. Tiempo restante → Presión de cronograma. B1 "Aceite de medianoche": presión → horas extra → tasa de finalización → menos trabajo restante. R1 "Burnout": horas extra →(demora) fatiga →(−) productividad → menos finalización → más presión. B2 "Recortar esquinas": presión → menos tiempo por tarea → más productividad → alivio. R2 "La prisa genera desperdicio": menos tiempo por tarea → más tasa de errores →(demora) retrabajo, menor productividad → más presión. (p. 8-9)
- **Fig. 5-10**: una demora se indica con dos rayitas (//) cruzando la flecha; ejemplo Precio →(+, demora) Oferta. Vensim: DELAY1/DELAY3 o SMOOTH en el vínculo. (p. 10)
- **Fig. 5-11 (demanda de nafta)**: Precio → viajes discrecionales (corto plazo, −); → uso del transporte público existente; → eficiencia de autos nuevos (demora de diseño) → eficiencia del parque (demora ~10 años de recambio); → densidad de asentamientos y nuevas líneas de transporte (demoras largas). Ante un salto de precio, el gasto sube primero y cae por debajo del inicial mucho después. Total de demora: más de una década. (p. 10-12)
- **Fig. 5-16**: Calidad deseada →(+) Brecha de calidad; Calidad →(−) Brecha; Brecha →(+) Programas de mejora →(+) Calidad (B). Café: Temperatura ambiente y del café → Diferencia → Tasa de enfriamiento →(−) Temperatura del café (B). Vensim: Enfriamiento = (T café − T ambiente)/Tiempo característico. (p. 15)
- **Fig. 5-17**: Calidad del producto → (demora) Percepción gerencial de calidad, con Sesgo del sistema de reportes y Sesgo hacia alta calidad (+) → Brecha percibida → Programas de mejora. Vensim: Calidad percibida = SMOOTH(Calidad × (1 + sesgo), tiempo de percepción). (p. 16-17)
- **Fig. 5-15**: Participación de mercado →(−) Costos unitarios, desagregado: Participación → Volumen de producción → Producción acumulada → Experiencia → (−) Costos unitarios. (p. 14)

## Reglas prácticas y errores comunes
- Incluir solo relaciones causales, por más alto que sea el R² o la significancia de una regresión; en sistemas sociales los experimentos controlados son raros, así que la cautela es mayor. (p. 1-2)
- Rotular todos los vínculos y los lazos principales. (p. 2)
- Determinar polaridad trazando el cambio, no solo contando signos. (p. 4)
- Si una polaridad es ambigua, desdoblar en caminos explícitos. (p. 6-7)
- Numerar y nombrar los lazos; dejar que el cliente proponga nombres. (p. 8-9)
- Marcar las demoras relevantes para la hipótesis o el horizonte. (p. 10)
- Variables: sustantivos, con dirección clara y sentido positivo. (p. 12-13)
- Diseño gráfico: (1) líneas curvas para retroalimentaciones; (2) lazos importantes en trayectorias circulares u ovales; (3) minimizar cruces; (4) no encerrar variables en símbolos sin significado (excepto rectángulos y válvulas para stocks y flujos); (5) iterar y redibujar. (p. 13)
- Ajustar el nivel de agregación al público: desagregar lo que no se entiende, agrupar lo ya entendido. (p. 14)
- No hacer un único diagrama gigante: impresiona pero no comunica. (p. 14-15)
- Hacer explícitos los objetivos de los lazos B y preguntar cómo se forman; no dibujar la meta cero de los procesos de decaimiento. (p. 15-16)
- Separar real de percibido, para hacer visibles demoras y sesgos de información. (p. 16-17)
- Triangular entrevistas con datos cuantitativos y cualitativos; entrevistar a todos los niveles y actores externos. (p. 17)

## Ejemplos y casos del texto
- Helados y homicidios: correlación por causa común (temperatura). (p. 1-2)
- Vitamina C, salvado de avena, natalidad y crecimiento, calidad y rentabilidad: preguntas causales difíciles de responder con correlaciones. (p. 2)
- Base de clientes con boca en boca y abandono: un lazo R y uno B. (p. 3-4)
- Precio e ingresos con elasticidad: polaridad ambigua resuelta con dos caminos. (p. 6-7)
- Motivación y objetivos de estiramiento: dos teorías opuestas que se integran como dos caminos. (p. 7-8)
- Taller de ingenieros con plazos: lazos Aceite de medianoche, Burnout, Recortar esquinas y La prisa genera desperdicio; los nombres cambiaron la conversación entre gerentes e ingenieros. (p. 8-9)
- Precio y oferta con demora de capacidad. (p. 10)
- Demanda de nafta: demoras múltiples, peor antes que mejor, dificultad política para subir impuestos. (p. 10-12)
- Costos y precio, elogios y moral, ganancias vs. pérdidas, felicidad vs. infelicidad: nombres correctos de variables. (p. 12-13)
- Curva de aprendizaje: desagregación de un vínculo poco claro. (p. 14)
- Calidad de producto y café: objetivos explícitos (decisión humana vs. ley física). (p. 15-16)
- Ejecutivos automotrices que manejan autos seleccionados y mantenidos: sesgo en la percepción de calidad. (p. 16)

## Aplicación a DiagnoSim
- **Causalidad**: no dibujar "día de la semana → ausentismo" como causa si es correlación con, p. ej., carga laboral de los pacientes; buscar la causa común. Tampoco "más equipos → más demoras" porque correlacionan en clínicas grandes.
- **Polaridad**: Tiempo de espera de turno →(+) Ausentismo; Ausentismo →(−) Estudios realizados; Recordatorios →(−) Ausentismo; Capacidad de informantes →(−) Backlog de informes vía tasa de informes (+ sobre el flujo de salida). Recordar que un flujo de entrada aumenta el stock "más de lo que habría estado", no que se muevan juntos (menos turnos otorgados no reduce la lista de espera).
- **Polaridad ambigua típica**: Overbooking → Estudios realizados puede parecer ±: desdoblar en Overbooking →(+) Turnos ocupados efectivos y Overbooking →(+) Congestión en sala →(+) Abandono/insatisfacción →(−) Demanda futura (con demora).
- **Lazos nombrables en una clínica** (equivalentes a la fig. 5-9): B1 "Horas extra" (backlog de informes → presión → horas extra de informantes → más informes); R1 "Agotamiento" (horas extra →demora→ fatiga → menor productividad); B2 "Informe express" (presión → menos tiempo por informe); R2 "Re-lectura" (menos tiempo → errores → adendas y re-informes → más backlog); R3 "Ausentismo por espera" (espera → ausentismo → turnos perdidos → menos capacidad efectiva → más espera); B "Turnos extra" (espera → apertura de agenda adicional → más realizados).
- **Demoras a marcar**: percepción de la espera por gerencia (reportes mensuales), contratación y capacitación de técnicos, compra de equipos, reacción de los médicos derivantes a la reputación. Posible peor antes que mejor: incorporar un resonador baja la capacidad durante la instalación y capacitación antes de subirla; capacitar técnicos les quita horas de agenda.
- **Nombres de variables**: "Pacientes en espera de turno" (no "se acumulan pacientes"); "Tasa de asistencia" o "Ausentismo" con dirección clara; preferir "Informes entregados a tiempo" a "informes no demorados".
- **Objetivos explícitos**: "Tiempo de entrega objetivo de informes", "Espera máxima aceptable para turno", "Ocupación objetivo de equipos"; preguntar de dónde salen (contrato con prepagas, benchmarking, historia). No dibujar meta para la salida de pacientes atendidos (decaimiento).
- **Real vs. percibido**: "Espera real" vs. "Espera percibida por la dirección" (SMOOTH con tiempo de reporte; posible sesgo si se mide solo turnos programados y no los que el paciente rechazó); "Calidad de informe real" vs. "percibida" (los derivantes no reportan todos los errores).
- **Presentación**: DiagnoSim debería entregar un CLD por lazo y una vista agregada, no un diagrama gigante; en Vensim, usar vistas (views) separadas por subsistema.
- **Entrevistas**: para construir la hipótesis, entrevistar a admisión, técnicos, informantes, coordinación de turnos, dirección y también pacientes y médicos derivantes; triangular con datos del RIS/PACS (tiempos reales).

## Ver también
- sterman-business-dynamics-cap04-structure-and-behavior (estructuras básicas R/B y demoras)
- sterman-business-dynamics-cap03 (CLD como herramienta de mapeo en el proceso de modelado)
- sterman-business-dynamics-cap06-stocks-and-flows (cuando el CLD necesita mostrar stocks y flujos)
- 05-lazos-causales, 06-retroalimentacion, 07-lazos-cerrados, 08-mapas-de-lazos-causales
- kim-systems-archetypes, senge-quinta-disciplina-cap04-05
