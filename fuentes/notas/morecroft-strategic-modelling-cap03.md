---
fuente: morecroft-strategic-modelling-cap03
autor: John D. W. Morecroft
obra: Strategic Modelling and Business Dynamics: A Feedback Systems Approach (2007)
capitulo: 3 — Modelling Dynamic Systems
paginas_pdf: 29
---
# Modelado de sistemas dinámicos

## Resumen
Los diagramas causales sirven para ampliar el pensamiento y comunicar lazos, pero no alcanzan para construir un simulador. Morecroft introduce los elementos que lo permiten: acumulación de stocks de activos (la "memoria" del sistema, complementaria de la realimentación), la red de coordinación (vínculos causales, flujos de información y conversores) y la formulación algebraica con consistencia dimensional. Lo ilustra con la acumulación de docentes en la Universidad Greenfield, los activos de BBC World Service y un modelo completo de crimen ligado a la droga, cuya simulación extendida revela anomalías (oferta negativa, escalada de precios sin ancla) que obligan a reformular y ampliar la frontera. El simulador es un motor de inferencia implacable que expone las consecuencias lógicas de los supuestos. (pp. 1, 24-28; libro pp. 63, 86-90)

## Conceptos clave
- **Límite de los diagramas causales**: buenos para la frontera y la comunicación, insuficientes como base de un modelo simulable; hace falta más resolución de la red causal. (p. 1)
- **Acumulación de stocks de activos**: tan fundamental como la realimentación y complementaria; los stocks acumulan cambio y almacenan el resultado de acciones pasadas; las decisiones pasadas influyen en las presentes a través de los stocks. (p. 1)
- **Balance de activos**: el desempeño depende del equilibrio entre stocks (aerolínea con muchos aviones y pocos pasajeros; fábrica con mucho inventario y máquinas ociosas). (p. 2)
- **Metáfora de la bañera**: si entra más de lo que sale, el nivel sube; si sale más, baja; si son iguales, se mantiene. (p. 2)
- **Red de stocks y flujos**: stock = rectángulo; flujo = válvula sobre flecha; fuente y sumidero = nubes fuera de la frontera. (p. 2)
- **Acumulación ≠ vínculo causal**: un stock integra sus flujos y no puede ajustarse instantáneamente; todo cambio pasa por los flujos. Esta inercia distingue las redes de stocks y flujos de los vínculos simples. (pp. 2-3, 5)
- **Falta de correlación visual stock-flujo**: el stock puede subir y bajar sin que entrada ni salida tengan esa forma; señal de que la acumulación es conceptualmente distinta de la causalidad simple. (p. 6)
- **Activos tangibles e intangibles**: misma matemática para personas, máquinas, aviones que para reputación, moral o calidad percibida. (p. 4)
- **Red de coordinación**: los lazos se forman cuando los flujos de un stock dependen, directa o indirectamente, del estado de otros stocks. (p. 8)
- **Vínculo causal** (flecha sólida), **flujo de información** (flecha punteada) y **conversor** (círculo que transforma entradas en una salida según reglas, leyes físicas o políticas operativas; detrás hay una ecuación). (pp. 8-9)
- **Política operativa como ajuste hacia meta**: la asignación de policías es un proceso de ajuste de stock típico (meta, brecha, tiempo de ajuste). (pp. 12, 17)
- **Unidades como disciplina de modelado**: buscar unidades consistentes obliga a introducir conceptos que operacionalizan los vínculos (p. ej. "sensibilidad de la comunidad al crimen" en reclamos por incidente). (pp. 10-11)
- **Consistencia dimensional**: las unidades a ambos lados de la ecuación deben coincidir; ayuda a elegir la operación aritmética correcta. (pp. 14-15)
- **Precio sin ancla**: si el cambio de precio es proporcional al precio actual y a la brecha, no hay precio objetivo; ante escasez crónica sube sin fin. (p. 17)
- **"Ghosting"/clonado**: duplicar visualmente variables entre sectores para reducir el "spaghetti" de conexiones; recuerda la invisibilidad de los lazos que cruzan fronteras organizacionales. (pp. 18-19)
- **Álgebra amigable**: ecuaciones legibles como oraciones, con nombres completos, organizadas por sector (stocks, conversores algebraicos, conversores gráficos), en correspondencia uno a uno con el diagrama. (p. 22)
- **Precisión engañosa**: redondear salidas a una precisión acorde al problema (0,833333 policías/mes ≈ 0,8 FTE). (p. 20)
- **Simulador como motor de inferencia**: muestra implacablemente las implicancias lógicas de los supuestos; la sorpresa revela fallas y puntos ciegos, primero para el propio modelador. (p. 24)
- **Todo lazo necesita un stock**: en un sistema dinámico cada lazo debe contener al menos una acumulación; el software rechaza conexiones circulares sin stock. (p. 26)
- **Beneficios del modelado**: diagnóstico de problemas, mundo virtual para experimentar complejidad dinámica, laboratorio de políticas; ver "el bosque sin perder los árboles"; vocabulario compartido con el equipo; las unidades agudizan la cuantificación de la estrategia; el diagrama orienta la recolección de datos. (pp. 27-28)

## Estructuras, diagramas y fórmulas
- **Ecuación de stock** (p. 4): `instructores(t) = instructores(t − dt) + (contratación − rotación)·dt`, INIT 0. En Vensim: `Instructores = INTEG(Contratación − Rotación, 0)`.
- **Greenfield, 12 meses** (Fig. 3.3, p. 4): contratación 5/mes, rotación 0 → 60 instructores, crecimiento lineal.
- **Greenfield, 36 meses** (Fig. 3.4, pp. 5-6): rotación 0 hasta mes 12, luego sube (2/mes en mes 15, 4 en 18, 6 en 21) hasta 10/mes en mes 27 y se mantiene. El stock crece, alcanza su pico cuando rotación = contratación (mes ~20) y luego cae aunque la rotación se estabilice, terminando ~1/4 lleno. Rotación es aquí una serie exógena (en Vensim, lookup de tiempo); un modelo completo la haría endógena (sueldo, carga, etc.).
- **Activos de BBC World Service** (Fig. 3.5, p. 7): stocks de Personal (contratación/renuncias), Calidad de programas (aumento/pérdida), Estudios (apertura/cierre), Idiomas (incremento/reducción), Corresponsales (contratación/despido), Transmisores (compra/desguace); fondos del gobierno a la izquierda, oyentes a la derecha. Ejemplo de cadena de coordinación: Personal → entrada de Calidad → entrada de Oyentes. (pp. 7-8)
- **Lazo causal del crimen** (Fig. 3.7, p. 10): Crimen ligado a drogas →(+) Pedido de acción policial →(+) Incautaciones →(−) Oferta →... el precio sube (+) → crimen (+): lazo R "espiral del crimen". Cuatro sectores: Comunidad, Departamento de policía, Mercado callejero, Mundo de los usuarios.
- **Comunidad** (Fig. 3.8, p. 11): `Pedido de acción policial [reclamos/mes] = Crimen [incidentes/mes] × Sensibilidad al crimen [reclamos/incidente]` (=5).
- **Policía** (Figs. 3.9, 3.15; pp. 11-12, 17-18): `Policías asignados = INTEG(Cambio en asignación, 10)`; `Cambio en asignación = (Asignación indicada − Policías asignados) / Tiempo para mover personal` (3 meses) [policías/mes]; `Asignación indicada = GRAPH(Pedido de acción)` con tabla (x; y): (0; 10), (500; 10), (1000; 12,5), (1500; 16,5), (2000; 26,5), (2500; 47,5), (3000; 69,5), (3500; 81), (4000; 88), (4500; 93), (5000; 95) — curva en S con techo de 95 policías; `Incautaciones [kg/mes] = Policías × Efectividad` (10 kg/policía/mes). La nube del pool de policías indica que está fuera de la frontera; si se quisiera ver el costo de oportunidad (menos policías en otras tareas) habría que convertirla en stock. En Vensim: `INTEG`, lookup `WITH LOOKUP` o variable tabla, ajuste de primer orden (equivalente a `SMOOTH` de la meta).
- **Mercado callejero** (Figs. 3.10, 3.14; pp. 12-13, 16-17): `Precio = INTEG(Cambio en precio, 400)` [£/kg]; `Cambio en precio = Precio × Presión para cambio de precio` [£/kg/mes]; `Presión = GRAPH(Brecha)` [fracción/mes] con tabla (x; y): (−1000; −0,203), (−600; −0,0925), (−200; −0,02), (0; 0), (200; 0,02), (600; 0,105), (1000; 0,223), no lineal con pendiente creciente y simétrica; `Brecha = Demanda − Oferta en la calle`; `Oferta en la calle = Oferta total − Incautaciones`; Oferta total = 500 kg/mes (constante). Formulación multiplicativa: si la presión es 0 el precio no cambia; el precio se realimenta a sí mismo (lazo R interno) y no tiene meta.
- **Usuarios** (Figs. 3.11-3.13; pp. 13-16): `Fondos requeridos [£/mes] = Demanda [kg/mes] × Precio [£/kg]` (multiplicativa: ambos efectos se potencian); `Crimen [incidentes/mes] = Fondos requeridos / Rendimiento promedio por incidente [£/incidente]` (=1000). Chequeo dimensional: (£/mes)/(£/incidente) = incidentes/mes; la alternativa multiplicativa daría £²/mes/incidente, unidad absurda (y 1000×100 = 100.000 incidentes vs. 10 correctos en el ejemplo numérico).
- **Condiciones iniciales** (p. 20): crimen 200/mes, fondos £200.000/mes (500 kg × £400), 1000 reclamos/mes, 10 policías asignados vs. 13 indicados, incautaciones 100 kg/mes, oferta en calle 400, brecha 100 kg/mes, presión +1%/mes. `Efectividad = 10 + STEP(0,12)` deja preparado un escalón de prueba.
- **Caso base 48 meses** (Fig. 3.17, pp. 20-22): crimen 446/mes y creciendo, 30 policías, incautaciones 296 kg/mes, oferta en calle 204 kg/mes, precio £893/kg.
- **Corrida de 60 meses anómala** (Fig. 3.20, pp. 24-26): reclamos >6000, crimen ×6, asignación indicada llega al techo de 95; en el mes 54 incautaciones = 500 = oferta total y luego la oferta en la calle se vuelve negativa; el precio sigue escalando exponencialmente.
- **Reformulación propuesta** (nota 8, p. 26): convertir la oferta en la calle en stock: `Oferta en la calle = INTEG(Cambio en oferta, 400)`; `Cambio = (Oferta indicada − Oferta en la calle)/Tiempo para afectar la oferta` (1 mes); `Oferta indicada = Oferta total − Incautaciones`; y `Efectividad = 10 × GRAPH(Oferta en la calle)` con una curva de 0 a 1 que es 1 con oferta alta, empieza a caer debajo de ~la mitad de la oferta inicial y es 0 con oferta 0 (rendimientos decrecientes). Esto resuelve la oferta negativa (control de primer orden) pero no la escalada de precios. (pp. 26-27)
- **Ampliación de frontera sugerida** (p. 27): endogeneizar la oferta total (precio alto atrae más oferta) para restituir equilibrio; el precio escala porque la demanda es totalmente inelástica y no hay ancla de costo.

## Reglas prácticas y errores comunes
- Anotar unidades junto a cada concepto desde el diagrama; si las unidades de causa y efecto no coinciden, falta un concepto intermedio que operacionalice el vínculo. (p. 11)
- Usar el análisis dimensional para decidir si sumar, restar, multiplicar o dividir; verificar con un ejemplo numérico de sentido común. (pp. 14-15)
- Multiplicar cuando la combinación de dos factores debe potenciar el efecto y cuando un factor nulo debe anular el resultado. (pp. 16-17)
- Antes de simular, dibujar a mano la trayectoria esperada como referencia para comparar. (p. 5)
- Las fuentes/sumideros (nubes) definen la frontera: convertir una nube en stock cuando importa el recurso que se agota en el otro extremo. (p. 12)
- Organizar ecuaciones por sector con nombres completos y correspondencia uno a uno con el diagrama. (p. 22)
- No confiar en la precisión aparente de las salidas; redondear a lo razonable. (p. 20)
- Calibrar parámetros con juicio experto y datos publicados, verificarlos con razonamiento lógico ("bootstrapping" entre parámetros: el rendimiento por crimen ayuda a inferir el precio). Los valores del modelo pedagógico no están calibrados. (p. 20)
- Extender el horizonte de simulación es un test diagnóstico: puede llevar la lógica más allá del sentido común y revelar falacias (stocks o flujos imposibles). (pp. 24-26)
- Ante una contradicción, empezar por la corrección menos disruptiva (una nueva relación no lineal) y, si no alcanza, repensar la frontera. (pp. 26-27)
- Cada lazo de realimentación debe pasar por al menos un stock; si no, hay simultaneidad (error de conexión circular). (p. 26)
- Un modelo pedagógico ilustra principios, no sirve como modelo de política; para eso se necesita calibración real (p. ej. Homer 1993, cocaína en EE.UU.). (p. 27)

## Ejemplos y casos del texto
- Aerolínea con aviones vacíos, fábrica con inventario y máquinas ociosas: desbalance de activos. (p. 2)
- Universidad Greenfield (12 y 36 meses): dinámica de la bañera y pico cuando entrada = salida. (pp. 3-7)
- BBC World Service: activos tangibles e intangibles para escenarios a 10 años y negociación presupuestaria. (pp. 7-8)
- Ducha (temperatura como conversor de flujos frío/caliente) y precio relativo de cervezas: ejemplos de conversores. (p. 9)
- Crimen y drogas: del lazo causal al simulador por sectores, formulación dimensional y anomalías. (pp. 10-27)

## Aplicación a DiagnoSim
- **Stocks** (activos de la clínica): Pacientes esperando turno, Turnos agendados, Pacientes en sala, Estudios pendientes de informe, Informes pendientes de entrega; recursos: Técnicos, Médicos informantes, Equipos operativos por modalidad; intangibles: Reputación/calidad percibida, Moral o fatiga del personal. Todos con `INTEG` y unidades explícitas.
- **Balance de activos**: muchos equipos con pocos técnicos o informantes = capacidad ociosa; mucha demanda con pocos equipos = lista creciente. El cuello se ve en qué stock se acumula.
- **Conversores con unidades**: `Estudios/día = MIN(Equipos × Horas operativas/Minutos por estudio, Técnicos × Estudios por técnico/día)`; `Informes/día = Informantes × Horas × Informes por hora`; `Ausentes/día = Turnos del día × Fracción de ausentismo`. Chequear (pacientes/día) a ambos lados.
- **Ajuste de recursos tipo policía**: `Cambio en informantes asignados = (Informantes indicados − Informantes asignados)/Tiempo de reasignación`, con `Informantes indicados = GRAPH(Backlog de informes)` saturando en el máximo disponible.
- **Anomalía análoga a la oferta negativa**: si `Informes emitidos = Informantes × Productividad` sin depender del backlog, con pocos estudios el backlog se vuelve negativo; corregir con `MIN(capacidad, Backlog/Tiempo mínimo de informe)` o productividad decreciente con backlog bajo.
- **Precio sin ancla → demora sin ancla**: una "demora percibida" que se ajusta solo sobre sí misma sin meta puede derivar; definir meta (demora objetivo) y tiempo de ajuste.
- **Frontera**: la nube de "demanda externa" de pacientes puede volverse endógena (derivaciones dependen de la demora/reputación); el pool de técnicos en otras sedes puede ser stock si se reasigna personal.
- **Test de horizonte**: correr 3-5 años además del horizonte base para detectar stocks negativos o escaladas.
- **Sectorización y clones**: sectores Agenda/Admisión, Sala/Estudios, Informes, Entrega, Personal; usar variables sombra (shadow variables) en Vensim para el equivalente al ghosting.

## Ver también
- sterman-business-dynamics-cap21 (tests de condiciones extremas, estructura y dimensiones)
- sterman-business-dynamics-cap06-stocks-and-flows, sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows
- warren-cap03-resource-accumulation, warren-cap04-strategic-architecture (balance de recursos)
- merrit-2010-mental-models-part-II (stocks, flujos, conversores en STELLA)
- 08-mapas-de-lazos-causales
