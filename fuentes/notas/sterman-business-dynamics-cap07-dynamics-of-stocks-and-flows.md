---
fuente: sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows
autor: John D. Sterman
obra: Business Dynamics. Systems Thinking and Modeling for a Complex World (Irwin/McGraw-Hill, 2000)
capitulo: 7 - Dynamics of Stocks and Flows (Dinámica de stocks y flujos)
paginas_pdf: 33 (contenido en pp. 1-32; p. 33 vacía). Numeración del libro: p. PDF + 230 (pp. 231-262)
---
# Dinámica de stocks y flujos: integración y diferenciación gráfica

## Resumen
El capítulo enseña a relacionar intuitivamente el comportamiento de un stock con el de sus flujos sin necesidad de cálculo: dada la trayectoria de los flujos, deducir la del stock (integración gráfica) y viceversa (diferenciación gráfica). Distingue equilibrio estático y dinámico, muestra que la acumulación genera inercia, suaviza señales y crea demoras (desfase de un cuarto de ciclo ante una oscilación). Dos casos muestran que entender la acumulación, aun sin modelar feedback, da conclusiones fuertes: el calentamiento global (estabilizar emisiones no estabiliza el clima) y la "guerra contra las drogas" (el stock de personas que alguna vez consumieron no puede caer como decían las encuestas). Cierra con reglas sobre el uso de variables exógenas para ajustar a datos.

## Conceptos clave
- **Relación básica**: la tasa neta de cambio de un stock es la suma de sus entradas menos la suma de sus salidas; el stock integra la tasa neta y la tasa neta es la derivada del stock. (p. 2; libro p. 232)
- **Equilibrio**: un stock está en equilibrio cuando no cambia (tasa neta = 0, entradas = salidas); un sistema lo está cuando todos sus stocks lo están. (p. 2)
- **Equilibrio dinámico**: entradas = salidas ≠ 0; el nivel es constante pero el contenido se renueva (senadores de EE.UU.: 100 con rotación). (p. 2)
- **Equilibrio estático**: todos los flujos son cero; mismo contenido siempre (cantatas conocidas de Bach). (p. 2)
- **Integración gráfica**: inferir la trayectoria del stock a partir del gráfico de su tasa neta; lo agregado en un intervalo es el área bajo la curva de la tasa neta. (p. 2-4; tabla 7-1)
- **Diferenciación gráfica**: inferir la tasa neta a partir de la pendiente (tangente) de la trayectoria del stock. (p. 2-3, 9-10)
- **dt (delta time)**: tamaño del intervalo en que se divide el tiempo; cantidad agregada en un intervalo = R × dt; unidades: (unidades/tiempo)·(tiempo) = unidades. (p. 3; ec. 7-1)
- **Integración de Euler**: sumar rectángulos R·dt; es el método más común en simulación; Runge-Kutta usa estimaciones más sofisticadas. El modelador elige dt para que la aproximación sea aceptable; reducir dt mejora la precisión. (p. 4, nota 1)
- **Valor inicial**: debe especificarse siempre; no puede deducirse de la tasa neta. (p. 6, tabla 7-2 paso 4)
- **Acumulación como inercia y memoria**: si la tasa sube y luego vuelve a cero, el stock no vuelve: queda en el nivel alcanzado; solo baja si la tasa neta se hace negativa. (p. 5)
- **Acumulación como suavizado**: un pulso rectangular con saltos discontinuos en la entrada produce una salida continua y suave. (p. 5)
- **Acumulación como demora**: ante una tasa neta sinusoidal, el stock oscila con el mismo período pero desfasado un cuarto de ciclo (picos del stock cuando la tasa neta cruza cero de + a −). (p. 7-8; fig. 7-3)
- **Máximos y mínimos del stock**: un máximo ocurre donde la tasa neta pasa de positiva a negativa; un mínimo donde pasa de negativa a positiva; punto de inflexión del stock donde la tasa neta alcanza un extremo. (p. 6, 8)
- **Limitación de la diferenciación**: de la trayectoria del stock solo se obtiene la tasa neta, no las entradas y salidas individuales (caja constante con flujos de 1 M o de 1.000 M por año). (p. 10-11)
- **Inercia del sistema climático**: los cambios de emisiones se reflejan muy lentamente en temperatura y persisten décadas. (p. 14)
- **Violación de conservación**: modelos (p. ej., DICE) que hacen desaparecer parte de las emisiones en un sumidero fuera del límite violan la conservación de masa. (p. 12)
- **Test de condiciones extremas**: simular un escenario límite (emisiones a cero en 2000) para revelar la estructura; la temperatura sigue subiendo unas tres décadas. (p. 14; fig. 7-8)
- **Flujos bidireccionales**: flujos con flecha en ambos extremos pueden ser positivos o negativos; una punta llena indica el sentido positivo. (p. 16; fig. 7-9)
- **Consistencia con la estructura de stocks**: los datos deben ser compatibles con la física de stocks y flujos; un stock cuya única salida es la muerte no puede caer más rápido que lo que permite la mortalidad. (p. 26)
- **Regla de variables exógenas**: no agregar exógenas cuya única función sea mejorar el ajuste histórico; deben justificarse con evidencia independiente, y las variables que participan de lazos relevantes para el propósito deben ser endógenas. (p. 29)
- **Ajuste punto a punto**: no hay que esperar un ajuste perfecto; lo importante es capturar los modos de comportamiento y puntos de giro. (p. 28)
- **Boom and bust en drogas**: los lazos positivos de crecimiento actúan rápido y los negativos (percepción de daño) con demora larga, lo que produce auge y caída característicos. (p. 30-31)

## Estructuras, diagramas y fórmulas
- **Integral como suma de áreas**: S(t2) = S(t1) + área bajo la tasa neta entre t1 y t2; numéricamente S(t+dt) = S(t) + dt·(Entradas(t) − Salidas(t)) (Euler). En Vensim: `Stock = INTEG(Entradas - Salidas, Stock inicial)` y en Model Settings se elige TIME STEP (dt) e integración Euler o Runge-Kutta. (p. 3-4; fig. 7-1)
- **Ocho pasos de la integración gráfica** (tabla 7-2): (1) graficar entrada total y salida total; (2) graficar tasa neta = entradas − salidas; (3) armar ejes separados para el stock debajo, alineados en el tiempo (las unidades son distintas); (4) marcar el valor inicial; (5) dividir la tasa neta en segmentos de comportamiento homogéneo y calcular el área de cada uno (rectángulo si es constante, triángulo si es lineal) sumándola al valor del stock; (6) dibujar la forma dentro del segmento según el signo y la tendencia de la tasa neta; (7) donde la tasa neta es cero, el stock es plano; cambios de signo marcan máximos/mínimos; (8) repetir. (p. 6)
- **Reglas de forma** (paso 6): tasa neta positiva y creciente → stock sube acelerando; positiva y decreciente → sube desacelerando; negativa y cada vez más negativa → baja acelerando; negativa y cada vez menos negativa → baja desacelerando. (p. 6)
- **Ejemplo pulso** (fig. 7-2): stock inicial 100; entrada 0 hasta t=10, 20 u/s entre 10 y 20, luego 0; salida 0. El stock queda en 100, sube linealmente con pendiente 20 hasta 300 en t=20 y permanece en 300. En Vensim la entrada se escribiría `PULSE(10, 10) * 20` o con `STEP(20,10) - STEP(20,20)`. (p. 5)
- **Ejemplo oscilación** (fig. 7-3): salida constante 100 u/mes; entrada 100 ± 50 con período 12 meses, máxima en t=0; stock inicial 500. El stock sube desacelerando hasta un máximo en el mes 3 (~596), baja con inflexión en el mes 6 (500), mínimo en el mes 9 (~404) y vuelve a 500 en el mes 12. (p. 7-8)
- **Solución analítica** (ec. 7-2 y 7-3): si R = 50·cos(2πt/12), entonces S = 50·(12/2π)·sin(2πt/12) + S0 = 50·(12/2π)·cos(2πt/12 − π/2) + S0: mismo período, amplitud multiplicada por 12/2π (≈96 unidades) y desfase de π/2 (un cuarto de ciclo). (p. 8)
- **Ejemplo de diferenciación** (fig. 7-5): stock 2000 baja linealmente a 1000 en 10 semanas → tasa neta −100/sem; en t=10 salto a +200/sem; de 10 a 20 sube desacelerando → tasa neta baja linealmente de 200 a 0 (máximo del stock en 20); de 20 a 30 baja acelerando → tasa neta de 0 a −200; en t=30 el stock se aplana → tasa neta salta a 0. Quiebres en la trayectoria del stock = saltos en la tasa neta. (p. 9-10)
- **Ciclo del carbono y balance de calor** (fig. 7-9, Fiddaman 1997): stocks CO2 en atmósfera, CO2 en capa de mezcla oceánica, CO2 en océano profundo (10 capas en el modelo), carbono en biomasa, carbono en humus; flujos de emisiones (desde una fuente considerada ilimitada), absorción por biomasa, respiración/fuego, descomposición, intercambio atmósfera-océano, difusión al océano profundo. Del lado térmico: calor en atmósfera y océano superior, calor en océano profundo; forzamiento radiativo neto = insolación − radiación al espacio; transferencia de calor superficie-profundo proporcional a la diferencia de temperatura (dos lazos B que igualan temperaturas); más temperatura → más radiación → enfriamiento (lazo B); más CO2 → menos radiación saliente para una temperatura dada. Lazos R mencionados: albedo (hielo/nieve), metano del permafrost, vapor de agua, capa de hielo antártica occidental. (p. 14-17)
- **Lógica de la inercia climática**: al anular emisiones, la entrada al stock de CO2 cae por debajo de las salidas y el stock empieza a bajar, pero lento (compensaciones de biomasa y océano); la temperatura sigue subiendo mientras la entrada de calor supere la salida, hasta que se igualan (~2030); luego baja lento porque el océano profundo devuelve calor. Estabilizar emisiones (entrada constante > salidas) hace que el stock de CO2 siga subiendo: más que se duplica para 2300 y la temperatura sube ~3 °C. (p. 18-19; fig. 7-10)
- **Estructura de usuarios de cocaína** (fig. 7-12, Homer 1993): Nunca usaron → (iniciación) → Usuarios casuales activos → (escalada) → Usuarios compulsivos activos; activos → (dejar) → Usuarios transicionales (usaron en el último año, no en el último mes) → (recaída) → activos; transicionales → tras un año → Ex-usuarios → (recaída) o abandono definitivo; muerte desde todos los stocks. Agregados comparables a encuestas: activos = uso en el último mes; activos + transicionales = último año; activos + transicionales + ex = alguna vez. (p. 22-23)
- **Stock "alguna vez usó"**: única entrada = iniciación; única salida = muerte (la emigración es despreciable); por lo tanto solo puede caer si las muertes superan las iniciaciones. Las encuestas mostraban una caída de 3,2% entre 1982 y 1988, físicamente imposible aun con iniciación cero. (p. 24-26)
- **Lazos del epidemia de cocaína** (fig. 7-13): R1 Boca a boca / exposición social; R2 Escala y aprendizaje del mercado (precio baja, pureza sube); B1 Interrupción de la oferta (incautaciones); B2 Limpiar las calles (arrestos); B3 Efectos negativos de salud y sociales; B4 Miedo al arresto; además subreporte (fracción de usuarios que mienten). La caída la explicaron B3 y B4 con demoras largas, no B1/B2. (p. 24-25, 30)

## Reglas prácticas y errores comunes
- Graficar stocks y flujos en ejes separados: tienen unidades distintas. (p. 6)
- Siempre especificar el valor inicial del stock. (p. 6)
- Elegir dt suficientemente chico para que la integración numérica sea aceptable para el propósito. (p. 4)
- Practicar integración y diferenciación gráficas aun teniendo formación matemática: la mayoría de los modelos realistas no tienen solución analítica. (p. 1-2, 32)
- No inferir entradas y salidas individuales a partir de la tasa neta. (p. 10-11)
- No intentar probar/refutar relaciones dinámicas correlacionando entrada y stock (emisiones vs. temperatura): la acumulación desfasa y distorsiona. (p. 18)
- Estabilizar un flujo de entrada no estabiliza el stock si sigue superando a la salida. (p. 18-19)
- Desconfiar de datos que violan la física de stocks y flujos; contrastarlos con la estructura de acumulación. (p. 26-27)
- Desagregar los stocks para que coincidan con las categorías de los datos disponibles y así poder comparar modelo vs. datos. (p. 23-24)
- Desagregar cuando las probabilidades de transición dependen de la categoría (casual vs. compulsivo; polvo vs. crack). (p. 22)
- No respetar la conservación (hacer "desaparecer" material en una nube) es un error de formulación. (p. 12)
- No meter exógenas solo para mejorar el ajuste; las variables en lazos importantes deben ser endógenas. (p. 29)
- Usar tests de condiciones extremas para entender la estructura. (p. 14)

## Ejemplos y casos del texto
- Bañera / agua agregada entre el minuto 1 y 2 con intervalos de 10 s: aproximación por rectángulos. (p. 3-4)
- Senado de EE.UU. y cantatas de Bach: equilibrio dinámico vs. estático. (p. 2)
- Pulso de entrada (fig. 7-2): el stock retiene memoria. (p. 5)
- Entrada sinusoidal (fig. 7-3): demora de un cuarto de ciclo. (p. 7-8)
- Diferenciación de un stock (fig. 7-5). (p. 9-10)
- Caja de una empresa: misma tasa neta con flujos muy distintos. (p. 11)
- Calentamiento global (Fiddaman 1997): temperatura sube décadas tras anular emisiones; estabilizar emisiones no estabiliza el clima; Kioto insuficiente. (p. 11-19; figs. 7-7 a 7-10)
- Bosque boreal canadiense (Goulden et al. 1998): predominan los lazos positivos de liberación de carbono. (p. 17)
- Guerra contra las drogas (Homer 1993, 1997): encuestas subestimaban consumo por subrepresentación de usuarios intensos y porque más gente mentía; el modelo con datos hasta 1989 anticipó el giro de los 90. (p. 20-31; figs. 7-11 a 7-16)
- Epidemia de cocaína de fines del siglo XIX y otras olas (opiáceos, heroína): patrón general de auge y caída autolimitado. (p. 31-32)

## Aplicación a DiagnoSim
- **Equilibrio dinámico en la sala de espera**: si llegan 30 pacientes/hora y se atienden 30/hora, el stock de pacientes esperando es constante pero se renueva; el equilibrio no implica cola cero.
- **Integración gráfica de la demanda diaria**: si las llegadas tienen picos matinales (onda) y la capacidad es constante, el máximo de pacientes en espera no coincide con el pico de llegadas sino con el momento en que llegadas = atención (cuando la tasa neta cruza a negativa); el stock va desfasado. Sirve para explicar por qué la sala colapsa "después" del pico.
- **Memoria del backlog de informes**: un pulso de estudios (p. ej., campaña de mamografías o un día con un médico ausente) deja un stock de estudios sin informar que no se reduce solo; solo baja si la tasa de informe supera la de estudios realizados. En Vensim: `Estudios realizados = Base + PULSE(t0, duracion) * Extra`.
- **Estabilizar no alcanza**: igual que con las emisiones, si se "estabiliza" el ingreso de turnos en un nivel que sigue por encima de la capacidad de informe, la demora de entrega seguirá creciendo; hay que llevar la entrada por debajo de la salida para bajar el backlog.
- **Diferenciación para diagnóstico**: con la serie histórica de "estudios pendientes de informe", la pendiente da la tasa neta (informes − estudios); pero para saber si el problema es más demanda o menos productividad hay que medir cada flujo por separado.
- **Consistencia de datos**: el acumulado de pacientes atendidos solo puede crecer; si un reporte muestra una caída, hay error de datos o cambio de definición. Cruzar turnos dados = atendidos + ausentes + reprogramados + cancelados + pendientes (conservación).
- **Desagregar como los datos**: definir stocks que coincidan con los indicadores de la clínica (p. ej., "informes con demora > 48 h") para poder calibrar.
- **Variables exógenas**: la demanda derivada puede ser exógena solo si no responde a la demora; si responde, debe ser endógena. No agregar series exógenas "para que ajuste".
- **dt**: con tiempos de estudio de minutos y horizonte de meses, elegir dt pequeño respecto del menor tiempo de residencia (p. ej., 0,125 o 0,0625 día) y verificar con la mitad.
- **Lazos con demora**: la reputación de la clínica (stock intangible) reacciona con demora a la demora de informes; los efectos negativos (pérdida de derivaciones) llegan tarde, como en el boom and bust.

## Ver también
- sterman-business-dynamics-cap06-stocks-and-flows
- sterman-business-dynamics-cap08-closing-the-loop
- sterman-business-dynamics-cap04-structure-and-behavior
- sterman-business-dynamics-cap03
- 10-dinamica-burbujas-expansion-colapso
- meadows-2009-thinking-in-systems-cap01-02
- warren-cap03-resource-accumulation
