---
fuente: sterman-business-dynamics-cap08-closing-the-loop
autor: John D. Sterman
obra: Business Dynamics. Systems Thinking and Modeling for a Complex World (Irwin/McGraw-Hill, 2000)
capitulo: 8 - Closing the Loop: Dynamics of Simple Structures (Cerrando el lazo: dinámica de estructuras simples)
paginas_pdf: 30 (contenido en pp. 1-29; p. 30 vacía; p. 9 es la figura 8-5, ilegible en texto). Numeración del libro: p. PDF + 262 (pp. 263-291)
---
# Cerrando el lazo: sistemas de primer orden, constantes de tiempo y dominancia de lazos

## Resumen
El capítulo une feedback y estructura de stocks y flujos en los sistemas más simples: los de un solo stock (primer orden). Los sistemas lineales de primer orden solo pueden generar crecimiento exponencial (lazo positivo), decaimiento exponencial o aproximación a una meta (lazo negativo) y equilibrio. Introduce el diagrama de fase (tasa neta vs. stock) para deducir la dinámica sin cálculo, las reglas del tiempo de duplicación y de la vida media (regla del 70), el tiempo de ajuste como constante de tiempo (63/86/95%), la superposición lineal y la necesidad de no linealidades para que cambie la dominancia de lazos, lo que produce crecimiento en S. Define formalmente la dominancia de lazos y demuestra que un sistema de primer orden en tiempo continuo no puede oscilar.

## Conceptos clave
- **Orden de un sistema o lazo**: número de stocks (variables de estado) que contiene; primer orden = un stock. (p. 2; libro p. 264)
- **Sistema lineal**: aquel cuyas tasas netas son sumas ponderadas (coeficientes constantes) de los stocks y las exógenas; cualquier otra forma es no lineal (productos de stocks, cocientes, MAX, etc.). "No lineal" en el sentido técnico no significa "no secuencial". (p. 2, nota 1)
- **Modos fundamentales**: lazo positivo → crecimiento exponencial; lazo negativo → búsqueda de meta. (p. 1-2; fig. 8-1)
- **Tasa fraccional de crecimiento (g)**: constante con unidades 1/tiempo que multiplica al stock en el lazo positivo lineal. (p. 3)
- **Diagrama de fase (phase plot)**: gráfico de la tasa neta de cambio (eje vertical) en función del stock (eje horizontal); muestra la estructura y permite deducir la dinámica: donde la tasa neta es positiva el stock crece, negativa decrece, cero hay equilibrio. (p. 1, 4-5)
- **Equilibrio inestable**: punto de tasa neta cero con pendiente positiva en el diagrama de fase; cualquier perturbación se amplifica (bola en la cima de una colina). En el lazo positivo lineal, S = 0. (p. 5)
- **Equilibrio estable**: punto de tasa neta cero con pendiente negativa; las desviaciones se autocorrigen (naranja en el fondo de un bol). (p. 12)
- **Equilibrio neutral**: tasa neta cero sobre un intervalo; perturbaciones no generan ni corrección ni divergencia. (p. 28, nota 13)
- **Tiempo de duplicación**: en crecimiento exponencial el stock se duplica en un tiempo fijo, independiente de su tamaño; caracteriza la fuerza del lazo positivo. (p. 6-7)
- **Regla del 70**: td ≈ 70 / (g en %); 7%/año duplica en 10 años; 3,4%/año en ~20 años. (p. 7)
- **Percepción errónea del crecimiento exponencial**: las personas extrapolan linealmente y lo subestiman mucho; mostrar más datos lo empeora y la formación matemática no ayuda. (p. 7-8)
- **Efecto horizonte**: con horizonte de 0,1 duplicaciones el crecimiento es imperceptible; con 1 parece lineal; con 10 se ve la aceleración; con 100 parece que "no pasa nada" hasta el final y se cree erróneamente que cambió la estructura. (p. 8; fig. 8-5 en p. 9)
- **Los límites llegan rápido**: como se duplica en tiempo fijo, el crecimiento exponencial alcanza sus límites de forma súbita; las no linealidades debilitan los lazos positivos y refuerzan los negativos. (p. 8, 10)
- **Exceso de confianza (overconfidence)**: los intervalos de confianza que la gente da son demasiado estrechos; más información aumenta la confianza sin mejorar la precisión; los expertos no son inmunes. (p. 10-12)
- **Fuentes de incertidumbre en modelos**: los intervalos estadísticos solo miden error muestral, no error de especificación (límite, estructura), que suele ser mayor; hacer análisis de sensibilidad paramétrico y estructural. (p. 12)
- **Decaimiento exponencial**: lazo negativo lineal con meta implícita cero; salida proporcional al stock. (p. 12)
- **Tasa fraccional de decaimiento (d)**: unidades 1/tiempo; su recíproca es la vida promedio de las unidades en el stock (ver cap. 11). (p. 12)
- **Meta explícita**: todos los lazos negativos tienen meta; en el decaimiento es implícita (cero), pero en general debe explicitarse (inventario deseado, dotación deseada). (p. 14)
- **Discrepancia (brecha)**: diferencia entre estado deseado y actual; puede ser negativa (exceso), en cuyo caso el flujo neto es negativo. (p. 14-15)
- **Tiempo de ajuste / constante de tiempo (AT, τ)**: parámetro que dice qué tan rápido se intenta cerrar la brecha; AT chico = corrección agresiva. Su recíproca es la tasa fraccional de ajuste. (p. 14-16)
- **Vida media (half-life)**: tiempo en que la brecha se reduce a la mitad; th = ln(2)·AT ≈ 0,7·AT. (p. 17)
- **Fracción de brecha corregida**: tras 1 AT se corrigió 63% (queda 37%); 2 AT 86-87%; 3 AT 95%; 4 AT 98%; 5 AT 99,3%. En la práctica el ajuste está completo a las 3-4 constantes de tiempo. (p. 17-18; fig. 8-12)
- **Por qué no se cierra todo en un AT**: la tasa inicial (brecha/AT) cerraría la brecha en AT si se mantuviera, pero al achicarse la brecha disminuye la acción correctiva (la tangente inicial corta la meta en t = AT). (p. 17)
- **Tiempo de asentamiento (settling time)**: tiempo para quedar dentro de un pequeño porcentaje del equilibrio tras un shock. (p. 17, nota 11)
- **Superposición**: en sistemas lineales el comportamiento total es la suma de los comportamientos de los lazos; la importancia relativa de los lazos nunca cambia; por eso se pueden resolver analíticamente por partes. (p. 22)
- **Sistemas reales son no lineales**: si las poblaciones reales crecen y luego se estabilizan, la dominancia debe cambiar, lo que exige no linealidades. La linealización alrededor de un punto de operación sigue siendo útil. (p. 22-23)
- **Capacidad de carga (C)**: población que el entorno puede sostener justo; ahí tasa fraccional de natalidad = tasa fraccional de mortalidad. (p. 24-25)
- **Crecimiento en S**: transición no lineal de dominancia del lazo positivo a dominancia del negativo a medida que el stock se acerca a su límite. (p. 23)
- **Punto de inflexión**: máximo de la tasa neta en el diagrama de fase; momento de crecimiento más rápido; ahí los lazos positivo y negativo se compensan exactamente. (p. 25-26)
- **Dominancia de lazos (definición formal, Richardson)**: en primer orden, domina el positivo si ∂(dS/dt)/∂S > 0; domina el negativo si < 0; no hay feedback neto si = 0. En sistemas de orden superior es más difícil porque un lazo con demora puede ser débil a corto plazo y fuerte a largo. (p. 26-27)
- **Los sistemas de primer orden no oscilan**: todo punto donde la tasa neta es cero es un equilibrio del sistema, así que el stock no puede pasar de subir a bajar; para oscilar hace falta al menos un lazo con dos stocks (segundo orden). En tiempo discreto sí pueden (mapa logístico) porque el paso de tiempo es una demora oculta con su propio stock. (p. 28, nota 14)

## Estructuras, diagramas y fórmulas
- **Linealidad** (ec. 8-1): dS/dt = a1·S1 + a2·S2 + ... + an·Sn + b1·U1 + ... + bm·Um, con a y b constantes; en forma matricial dS/dt = A·S + B·U. Ejemplos no lineales: a1·S1·S2, a1·S1/S2, MAX(0, a1·S1). (p. 2-3, notas 1-2)
- **Primer orden general** (ec. 8-2, 8-3): S = INTEGRAL(Flujo neto, S(0)); Flujo neto = f(S). Vensim: `S = INTEG(Flujo neto, S inicial)`. (p. 3)
- **Lazo positivo lineal** (ec. 8-4, 8-5): Flujo neto = g·S → S(t) = S(0)·exp(g·t). Derivación por separación de variables: dS/S = g·dt → ln S = g·t + c → S = c*·exp(g·t), con c* = S(0). Ejemplos: Interés neto = Tasa de interés × Capital; Nacimientos netos = Tasa fraccional neta de natalidad × Población. (p. 3-4; fig. 8-2)
- **Diagrama de fase del lazo positivo** (fig. 8-3, 8-4): recta por el origen con pendiente g; flechas alejándose de S = 0; con g = 0,7%/período y S(0)=1 se duplica cada 100 períodos. Cambiar g cambia la pendiente y la velocidad pero no la forma exponencial. (p. 4-6)
- **Tiempo de duplicación** (ec. 8-10, 8-11): td = ln(2)/g ≈ 0,7/g = 70/(100·g). (p. 7)
- **Tiempo discreto** (nota 6): S(t) = S(0)·(1 + g/p)^(p·t), con p períodos de capitalización; td = ln(2) / (p·ln(1 + g/p)); 7% anual capitalizado anualmente duplica en 10,24 años vs. 9,90 continuo. (p. 7)
- **Decaimiento exponencial** (ec. 8-12, 8-13): Flujo neto = −Salida = −d·S → S(t) = S(0)·exp(−d·t). Ejemplos: Muertes = Tasa fraccional de mortalidad × Población; Depreciación = Valor libro / Vida útil del activo (d = 1/vida útil). Con d = 5% y S(0) = 100, salida inicial 5 u/período. Vensim: `Salida = Stock / Tiempo de vida promedio`. (p. 12-14; figs. 8-6, 8-7, 8-8)
- **Lazo negativo con meta explícita** (ec. 8-14, 8-15): Flujo neto = f(S, S*); forma más simple: Flujo neto = Discrepancia/AT = (S* − S)/AT. Unidades: brecha (unidades) / AT (tiempo) = unidades/tiempo. Ejemplos: Producción neta de inventario = (Inventario deseado − Inventario)/AT; Contratación neta = (Dotación deseada − Dotación)/AT. Con inventario deseado 100 y actual 60: AT = 1 semana → 40/sem inicial; AT = 2 → 20/sem; AT = 0,5 → 80/sem. En Vensim: `Ajuste neto = (Deseado - Stock) / Tiempo de ajuste`; `Stock = INTEG(Ajuste neto, inicial)`. (p. 14-15; fig. 8-9)
- **Diagrama de fase con meta** (fig. 8-10): recta de pendiente −1/AT que corta el eje en S = S* (equilibrio estable); desde abajo sube desacelerando, desde arriba baja desacelerando (fig. 8-11, meta 100, S(0) = 0 y 200, AT = 20). (p. 16)
- **Solución analítica** (ec. 8-16): S(t) = S* − (S* − S(0))·exp(−t/AT); exp(−t/AT) es la fracción de la brecha inicial que queda. (p. 17)
- **Vida media** (ec. 8-17, 8-18): 0,5 = exp(−th/AT) → th = AT·ln(2) = ln(2)/d ≈ 0,70·AT = 70/(100·d). (p. 17)
- **Tabla de la fig. 8-12**: t = 0, AT, 2AT, 3AT, 4AT, 5AT → fracción restante 1,00; 0,37; 0,14; 0,05; 0,02; 0,007. (p. 18)
- **Ejercicio de búsqueda de meta** (figs. 8-13, 8-14): dotación deseada pasa de 1000 a 2000 en la semana 4 y baja a 1500 en la 12, con AT = 4 y luego AT = 2; y con meta creciendo linealmente desde la semana 4 (la dotación no alcanza la meta: queda un rezago permanente). Solo el enunciado; la resolución no está en el texto. Vensim: `Dotacion deseada = 1000 + STEP(1000, 4) - STEP(500, 12)` o `RAMP(pendiente, 4, FINAL TIME)`. (p. 19-20)
- **Sistema multilazo lineal** (ec. 8-19 a 8-21): Población = INTEGRAL(Nacimientos netos, P(0)); Nacimientos netos = BR − DR = b·P − d·P = (b − d)·P. Solo tres comportamientos: b > d crecimiento exponencial; b = d equilibrio; b < d decaimiento a cero (fig. 8-15). (p. 20-22)
- **Población no lineal / logística** (ec. 8-22, fig. 8-16): Nacimientos netos = b(P/C)·P − d(P/C)·P, con tasas fraccionales función de la densidad P/C. Lazos: R (población → nacimientos), B (población → muertes), y dos B más a través de P/C que bajan la natalidad fraccional y suben la mortalidad fraccional. Forma de las funciones (fig. 8-17, 8-18): planas mientras sobran recursos, luego natalidad fraccional cae hacia cero y mortalidad sube cada vez más; se cruzan en P/C = 1; tasa fraccional neta positiva bajo C, cero en C y cada vez más negativa sobre C. En Vensim: `Tasa fraccional natalidad = Natalidad normal * Tabla efecto densidad en natalidad(Poblacion/Capacidad)` con lookups. (p. 23-25)
- **Diagrama de fase no lineal** (fig. 8-19): nacimientos crecen casi linealmente para P << C, llegan a un máximo y caen a cero; muertes crecen cada vez más rápido; la curva de nacimientos netos tiene un máximo en (P/C)inf, donde la población crece más rápido (inflexión); a la izquierda domina el lazo positivo (pendiente +) y a la derecha el negativo (pendiente −); P = 0 inestable, P = C estable. (p. 25-26)
- **Trayectorias** (fig. 8-20): con P(0) << C, curva en S con inflexión en (P/C)inf; con P(0) >> C, caída rápida hacia C. (p. 26-27)
- **Dominancia formal** (ec. 8-23): ∂Ṡ/∂S > 0 → domina positivo; = 0 → sin feedback neto; < 0 → domina negativo, con Ṡ = dS/dt. (p. 27)

## Reglas prácticas y errores comunes
- Verificar unidades en cada ecuación: g y d en 1/tiempo; brecha/AT en unidades/tiempo. (p. 3, 12, 14)
- Explicitar las metas de los lazos negativos en lugar de dejarlas implícitas. (p. 14)
- Usar la regla del 70 para estimar duplicaciones y vidas medias de cabeza. (p. 7, 17)
- Esperar 3-4 constantes de tiempo para considerar completo un ajuste; tras 4 AT lo restante suele estar por debajo de la precisión de medición. (p. 17)
- Al omitir demoras en la corrección (producción, contratación) se supone un sistema de primer orden; incluirlas agrega stocks y puede generar oscilación. (p. 14, 28)
- No suponer linealidad por comodidad analítica: un modelo lineal no puede cambiar de lazo dominante, y todo sistema real que crece y se estabiliza tiene no linealidades. (p. 22)
- Considerar condiciones extremas al dibujar funciones no lineales (¿qué pasa con poblaciones muy chicas o muy grandes?). (p. 24)
- Si se observa oscilación, buscar al menos dos stocks en el lazo (demoras); si el modelo en tiempo discreto oscila con un solo stock, sospechar de un dt demasiado grande. (p. 28, nota 14)
- Contra el exceso de confianza: listar razones por las que uno podría estar equivocado, explicitar supuestos, buscar opiniones diversas (sobre todo críticos), desconfiar de afirmaciones de certeza absoluta, y hacer análisis de sensibilidad de parámetros y de estructura/límite. (p. 11-12)
- No extrapolar linealmente procesos que crecen por realimentación positiva. (p. 7-8)

## Ejemplos y casos del texto
- Cuenta bancaria con interés y población: lazo positivo lineal. (p. 3-4; fig. 8-2)
- Doblar una hoja 42 veces (~440.000 km) y 100 veces: subestimación del crecimiento exponencial. (p. 8)
- Nenúfar que cubre el estanque el día 30 (mitad el día 29): los límites llegan de golpe. (p. 8)
- Arroz en el tablero de ajedrez: agotamiento de recursos. (p. 10)
- PBI de EE.UU. 3,4%/año: ~10 duplicaciones en 200 años. (p. 7)
- Lichtenstein, Fischhoff, Oskamp: estudios de exceso de confianza; meteorólogos y jugadores de cartas bien calibrados. (p. 10)
- Encuesta de Nordhaus sobre daños del calentamiento: expertos con bandas estrechas que excluyen a otros expertos. (p. 11)
- Challenger: NASA estimaba falla en 1 en 100.000. (p. 11)
- Muerte de población y depreciación de activos: decaimiento exponencial. (p. 12-13)
- Inventario y fuerza laboral: lazo negativo con meta explícita y tiempo de ajuste. (p. 14-15)
- Población con natalidad y mortalidad constantes: superposición lineal. (p. 20-22)
- Población con capacidad de carga fija: crecimiento en S por cambio de dominancia. (p. 23-27)
- Verhulst (logística, 1844), Lotka-Volterra, Ueda y el caos: historia de lo no lineal. (p. 22)

## Aplicación a DiagnoSim
- **Primer orden con meta: dotación de técnicos o médicos informantes**: `Contratacion neta = (Tecnicos deseados - Tecnicos) / Tiempo de ajuste de dotacion`; con AT = 8 semanas, a las 8 semanas se cubrió ~63% de la brecha, a las 16 ~86% y a las 24 ~95%; vida media ≈ 5,6 semanas. Si la demanda (y la dotación deseada) crece en rampa, la dotación queda siempre rezagada (ejercicio de la fig. 8-14).
- **Decaimiento: salida de la cola de informes**: `Tasa de informes = Estudios sin informar / Tiempo promedio de informe` (d = 1/tiempo de informe); con tiempo promedio de 2 días, la mitad del backlog inicial (sin nuevos ingresos) se resuelve en ~1,4 días y el 95% en ~6 días. La recíproca de d es el tiempo de residencia promedio (Little: Stock = Flujo × tiempo de residencia en equilibrio).
- **Combinar con restricción de capacidad**: la salida lineal se vuelve no lineal con `MIN(Estudios sin informar/Tiempo minimo, Capacidad de informe)`; cuando la capacidad restringe, el lazo de primer orden pierde fuerza y el backlog crece linealmente: cambio de dominancia.
- **Diagrama de fase para la clínica**: graficar tasa neta del backlog (estudios realizados − informes) vs. backlog; si la curva cruza cero con pendiente negativa hay un nivel de backlog estable; si la saturación hace la pendiente positiva (p. ej., más backlog → más reclamos que consumen tiempo de los médicos → menos productividad), aparece un equilibrio inestable y riesgo de colapso.
- **Lazo positivo de demanda**: reputación/boca a boca de la clínica → más derivaciones → más pacientes satisfechos → más reputación (R); con capacidad fija, la demora creciente aporta el B que lleva a crecimiento en S (capacidad de carga = capacidad instalada de equipos). En Vensim, el efecto de la demora en la atracción es una tabla lookup normalizada (demora/demora de referencia), análoga a b(P/C).
- **Ausentismo como fracción**: `Ausencias = Turnos del dia * Fraccion de ausentismo`, con la fracción como función (lookup) de la demora entre la reserva y el turno: más demora → más ausentismo → más turnos perdidos (y, si se reprograma, más stock de turnos pendientes).
- **Oscilación**: si aparecen ciclos (contratar de más y luego de menos), el modelo necesita al menos dos stocks en el lazo (p. ej., Técnicos en entrenamiento + Técnicos experimentados, o una demora de percepción con SMOOTH); un solo stock no oscila.
- **Dominancia como test del agente**: para explicar una trayectoria simulada, DiagnoSim puede evaluar el signo de ∂(tasa neta)/∂(stock) en distintos tramos para decir qué lazo domina (R mientras el backlog acelera, B cuando desacelera).
- **Sensibilidad**: correr el modelo variando tiempos de ajuste, productividades y tablas lookup, y también el límite (demanda endógena vs. exógena), por el problema de exceso de confianza.

## Ver también
- sterman-business-dynamics-cap06-stocks-and-flows
- sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows
- sterman-business-dynamics-cap04-structure-and-behavior
- 09-estructuras-dinamicas-fundamentales
- 06-retroalimentacion
- meadows-2009-thinking-in-systems-cap01-02
- kim-systems-archetypes
