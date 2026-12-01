---
fuente: sterman-business-dynamics-cap21
autor: John D. Sterman
obra: Business Dynamics: Systems Thinking and Modeling for a Complex World (2000)
capitulo: 21 — Truth and Beauty: Validation and Model Testing
paginas_pdf: 48
---
# Verdad y belleza: validación y testeo de modelos

## Resumen
Sterman sostiene que ningún modelo puede "validarse" o "verificarse" en sentido estricto, porque todos son simplificaciones erróneas de la realidad; la pregunta relevante es si el modelo es útil para un propósito dado. El testeo debe diseñarse para descubrir fallas y limitaciones (modo reflexivo), no para "probar" que el modelo está bien (modo protectivo). El capítulo presenta preguntas que todo usuario de modelos debería hacer (Tabla 21-1), pautas de documentación y replicabilidad (Tabla 21-2) y una batería de 12 tests (Tabla 21-4): adecuación de frontera, evaluación de estructura, consistencia dimensional, evaluación de parámetros, condiciones extremas, error de integración, reproducción de comportamiento, anomalías de comportamiento, miembro de familia, comportamiento sorpresa, análisis de sensibilidad y mejora del sistema. Ningún test aislado alcanza; el testeo es iterativo, multidimensional y empieza el primer día del proyecto. (pp. 1-2, 14-17, 46-47; libro pp. 845-846, 858-861, 890-891)

## Conceptos clave
- **Imposibilidad de validar/verificar**: verificar implica establecer la verdad; como todo modelo (mental o formal) difiere de la realidad en infinitos aspectos, solo los enunciados puramente analíticos (lógica cerrada) pueden demostrarse. Para modelos corresponden adjetivos como "útil", "esclarecedor", "que inspira confianza". (p. 2; libro p. 846)
- **Falsacionismo (Popper) y sus límites**: Popper propone que una teoría científica debe ser refutable; pero como todo modelo es falso, todos pueden refutarse con algún test, y a la vez cualquier proposición puede "rescatarse" con hipótesis auxiliares. (pp. 3-4)
- **Tesis de Quine-Duhem**: un experimento nunca testea la teoría sola sino la teoría junto con infinitos supuestos auxiliares (instrumentos, condiciones); por eso siempre se puede ajustar la teoría a cualquier dato sin abandonar su núcleo. (p. 4)
- **Hipótesis auxiliar**: supuesto adicional que salva una teoría ante datos contrarios; a veces fértil (descubrimiento de Neptuno), más a menudo sirve para blindarla (epiciclos ptolemaicos). (pp. 4-5)
- **Paradigma (Kuhn)**: comunidad autoconsistente que comparte teoría, métodos, estándares de prueba y ejemplos; los paradigmas son inconmensurables. Abandonar una teoría es siempre una elección humana, no impuesta por la realidad. (p. 5)
- **Carácter social de la validación**: modelar es comunicar y persuadir entre modeladores, clientes y afectados; cada uno juzga con sus criterios; el objetivo es construir entendimiento compartido. (p. 6)
- **"La elección es qué modelo usar"**: siempre se decide con algún modelo (mental o formal); demorar la acción buscando el modelo perfecto también es una decisión con consecuencias. (p. 6, p. 46)
- **Múltiples puntos de contacto**: en vez de un único test de aprobado/reprobado, buscar muchos contactos entre modelo y realidad, con muchas fuentes de datos; construir y testear teoría están entrelazados en un lazo iterativo. (p. 6)
- **Propósito como criterio**: utilidad ¿para qué? y ¿para quién? Frontera, horizonte temporal y nivel de agregación se juzgan contra el propósito. (p. 7)
- **Frontera del modelo**: define qué es endógeno, exógeno o excluido. Tratar algo como exógeno u omitirlo corta todos los lazos que pasan por esa variable; las fronteras angostas son la mayor fuente de resistencia a las políticas. (p. 7)
- **Sesgos y valores**: no hay teorías ni modelos libres de valores; hay que preguntar por los sesgos del modelador y del cliente. (p. 7)
- **Costo y tiempo de corrida**: si correr el modelo es caro o lento, casi seguro no se hizo suficiente sensibilidad y el modelador tiende a ponerse a la defensiva frente a cambios. (pp. 7-9)
- **Tres tipos de datos (Forrester)**: numéricos (series de tiempo, cortes transversales), escritos (procedimientos, organigramas, informes, mails, archivo) y mentales (lo que la gente sabe, cómo se decide realmente, cómo se manejan las excepciones; se obtienen por entrevistas y observación). La base mental es órdenes de magnitud mayor que la escrita, y esta que la numérica. (p. 9)
- **Variables duras vs. blandas**: duras = con métrica y datos numéricos; blandas = sin ellos (metas, percepciones, expectativas, moral, confianza). Ambos tipos de datos pueden estar sesgados. (p. 9)
- **Omitir una variable = asignarle efecto cero**: excluir algo importante por falta de datos es menos científico que estimarlo con criterio, porque cero es casi seguro el valor equivocado (idea de Forrester). (p. 10)
- **Estimación judgmental temprana + sensibilidad**: al inicio, estimar parámetros con experiencia para tener el modelo corriendo; la sensibilidad indica cuáles merecen más esfuerzo de medición. (p. 10)
- **Error opuesto**: despreciar los datos numéricos y la estadística también es un error ("descuidado y perezoso"); medir rigurosamente es antídoto contra el empirismo casual. (p. 10)
- **Documentación**: parte integral del modelado, no un paso final; sin ella el trabajo no es ni científico ni útil; documentar mientras se construye detecta errores temprano. (p. 11)
- **Replicabilidad**: que terceros puedan reproducir todos los resultados solo con la documentación; no aceptar resultados de un modelo que no se puede replicar. (pp. 11-14)
- **Add-factoring (factores de ajuste)**: sumar un "fudge factor" a la salida del modelo para que coincida con la intuición del modelador; es engañoso aunque se declare, porque vende el modelo mental con autoridad científica y elimina todo control sobre los sesgos. (p. 13)
- **Modelado protectivo vs. reflexivo** (Tabla 21-3): protectivo = probar un punto, ocultar supuestos, usar datos selectivamente, apoyar respuestas preelegidas, reforzar la autoridad del modelador. Reflexivo = promover la indagación, exponer supuestos, motivar la mayor variedad de tests empíricos, desafiar preconceptos y aceptar múltiples puntos de vista, involucrar a la comunidad más amplia, empoderar al cliente. Paradójicamente, el modo reflexivo genera más confianza. (p. 14)
- **Free lunch ("almuerzo gratis")**: actividad que en la realidad requiere recursos y en el modelo ocurre sin ellos (p. ej., producción que iguala instantáneamente a la deseada). (p. 19)
- **Control de primer orden sobre salidas**: toda salida de un stock físico no negativo debe tender a cero cuando el stock tiende a cero, mediante un lazo negativo de primer orden (sin demora en el lazo). (p. 19)
- **Fudge factor dimensional**: parámetro sin significado real introducido solo para cuadrar unidades. (p. 22)
- **Hipótesis mantenidas**: supuestos que deben cumplirse para que una técnica de estimación sea válida. (p. 23)
- **Subidentificación**: más de un conjunto de parámetros ajusta igual de bien los datos; hace falta criterio basado en conocimiento del sistema. (p. 23)
- **Estimación de modelo parcial (Homer)**: aislar una regla de decisión, cortar los lazos y alimentar sus entradas con datos históricos para calibrar sus parámetros. (pp. 23-24)
- **Significancia estadística ≠ causalidad**: indica ajuste y que la correlación probablemente no es azar; no prueba relación causal. Una relación puede ser no significativa por pocos datos o poca variación y aun así ser real e importante. (p. 24)
- **"Reality checks"** (Peterson y Eberlein): nombre de los tests de condiciones extremas por simulación. (p. 26)
- **Error de DT**: dinámica espuria introducida por el paso de integración o el método numérico. (p. 28)
- **Ajuste punto a punto**: métricas de error entre dato y simulación en cada punto (R², MAE, MAPE, RMSE, Theil). (pp. 30-31)
- **Falacia de afirmar el consecuente**: que el modelo ajuste los datos no prueba que sea correcto; infinitos modelos ajustan los mismos datos y divergen fuera del rango histórico. (p. 35)
- **Loop knockout**: anular un lazo para ver si su ausencia produce comportamiento anómalo, evidencia de su importancia. (p. 36)
- **Tres tipos de sensibilidad**: numérica (cambian los valores), de modo de comportamiento (cambia el patrón: p. ej. de ajuste suave a oscilación) y de política (se invierte el efecto o la conveniencia de una política). En sistemas humanos importan sobre todo las dos últimas. (pp. 39-40)
- **Sobreconfianza en rangos**: los intervalos (judgmentales o de regresión) subestiman la incertidumbre real; testear al menos el doble del rango plausible. (p. 40)
- **Bandas de confianza dinámicas (Monte Carlo)**: envolvente de muchas simulaciones con parámetros muestreados; no es una trayectoria. (pp. 41-42)
- **ANT (Automated Nonlinear Test, Miller)**: usar un optimizador con una función objetivo diseñada para "romper" el modelo, buscando combinaciones de parámetros que produzcan resultados irreales o inviertan políticas. (p. 43)
- **Evaluación prospectiva**: diseñar desde el inicio cómo se medirá si el proyecto mejoró el sistema. (p. 44)
- **Sesgo retrospectivo (hindsight)**: tras ver resultados el cliente dice "era obvio"; antídoto: documentar los modelos mentales antes de empezar. (p. 39)

## Estructuras, diagramas y fórmulas
- **Stock físico con control de primer orden**: la salida debe estar limitada por el stock; p. ej. en Vensim `Envíos = MIN(Envíos deseados, Inventario / Tiempo mínimo de procesamiento)`. Cualquier demora dentro de ese lazo permite stocks negativos. (p. 19)
- **Ejemplo de stock negativo (Andersen y Sturis)**: `Inventario = INTEG(Producción − Envíos, Inv0)`; `Envíos = Clientes × Ventas promedio por cliente` (constante); `Clientes = INTEG(Captación − Deserción, C0)`; `Deserción = Clientes / Vida normal del cliente × Efecto de disponibilidad`, con el efecto creciente en función de (Inventario deseado − Inventario)/Inventario deseado. Falla: si el inventario cae a cero (un incendio), los envíos siguen porque los clientes aún no cambiaron → inventario negativo. Corrección: los envíos deben depender directamente del inventario. (pp. 20-21; libro pp. 864-865)
- **Ejercicios de condiciones extremas propuestos** (p. 27-28):
  1. Make-to-order: `Backlog = INTEG(Pedidos − Envíos)`; `Pedidos = Pedidos ref × (Precio/Precio ref)^ed` con ed<0; `Ingresos = Precio × Envíos`; `Envíos = Capacidad × Utilización`; `Utilización = f(Producción deseada/Capacidad)` con f(0)=0, f(1)=1, f(∞)=f_max; `Producción deseada = Backlog / Demora objetivo de entrega`. (análisis propio, el texto no da la solución: precio→∞ o →0, capacidad 0, backlog 0.)
  2. Modelo de crecimiento de mercado de Forrester: `Capacidad = INTEG(Recepciones)`; `Recepciones = DELAY3(Pedidos de capacidad, Demora)`; `Capacidad en pedido = INTEG(Pedidos − Recepciones)`; `Pedidos de capacidad = Capacidad × Fracción de expansión` (la fracción depende de la demora de entrega percibida vs. meta). (análisis propio: capacidad 0 nunca puede crecer.)
  3. Demanda lineal `a0 + a1·Precio + a2·Demora + a3·Publicidad + a4·Calidad` y log-lineal `a0·Precio^a1·Demora^a2·Publicidad^a3·Calidad^a4` (a1,a2<0; a3,a4>0). (análisis propio: demanda negativa en la lineal; demanda cero si publicidad = 0 en la multiplicativa.)
  4. Proyecto: `Tareas restantes = INTEG(Nuevas tareas − Finalización)`; `Finalización = MIN(Tareas restantes/DT, Mano de obra × Productividad × Jornada)`. (análisis propio: dividir por DT hace depender la regla del paso de integración; el backlog agregado diseño-prototipo-prueba se podría vaciar en un solo DT.)
- **Regla correctiva genérica y knockout**: `Acción correctiva = (Estado deseado − Estado) / Tiempo de ajuste`; se anula el lazo poniendo el tiempo de ajuste ≈ infinito; también: demoras de información → infinito, o funciones no lineales y = f(x) → 1 para todo x. (p. 36)
- **Métricas de ajuste** (Tabla 21-5, p. 31): con Xm = simulado, Xd = dato, n puntos:
  - R² = r² (cuadrado del coeficiente de correlación; la forma 1 − Σe²/Σ(Xd − media)² supone sesgo 0).
  - MAE = (1/n)·Σ|Xm − Xd| (unidades de la variable).
  - MAPE = (1/n)·Σ|Xm − Xd|/Xd (adimensional; no usar si hay datos cercanos a cero).
  - MAE/Media = MAE / media(Xd) (alternativa robusta adimensional).
  - MSE = (1/n)·Σ(Xm − Xd)²; RMSE = √MSE (penaliza mucho los errores grandes).
  - Theil: MSE se descompone en sesgo (U^M), varianza desigual (U^S) y covariación desigual (U^C), con U^M + U^S + U^C = 1.
- **Interpretación de Theil** (Tabla 21-6, p. 32): (a) U^M≈1: simulado = dato + sesgo → error sistemático, corregir parámetros. (b) U^S≈1, tendencias distintas → sistemático, revisar supuestos. (c) U^S≈1, misma fase pero distinta amplitud de ciclo → sistemático, mirar factores de amplitud/amortiguamiento. (d) modelo constante y datos con ruido/ciclos → sistemático si el ciclo es parte del propósito, no sistemático si no. (e) mismo ciclo con desfase → U^C grande; sistemático si la fase importa y el modelo es forzado por datos históricos. (f) error de media cero → U^C grande, no sistemático. Ideal: error chico y concentrado en U^C. (pp. 31-33)
- **Por qué R² engaña**: si dato y modelo crecen exponencialmente a la misma tasa con el mismo error aleatorio, R² sube con la tasa de crecimiento aunque el error sea idéntico. (p. 30)
- **Ruido destruye la predicción puntual** (Fig. 21-1): dos corridas del modelo inventario-fuerza laboral idénticas salvo la secuencia de ruido en productividad (desvío 5%, tiempo de correlación 4 semanas) divergen poco después de la semana 200 aunque el "modelo" sea perfecto. (p. 34)
- **Análisis mejor/peor caso** (Fig. 21-2): difusión de producto; base: efectividad publicitaria 0,01/año, tasa de contacto 100/año, consumo 0,2 unid/año/adoptante. Mejor caso 0,0075 / 75 / 0,4; peor 0,02 / 150 / 0,1. Mismo patrón (boom y caída), pero en el peor la demanda cae ~90% tras pico a 1,5 años; en el mejor ~40%. (p. 41)
- **Monte Carlo** (Fig. 21-3): 500 corridas con los tres parámetros normales independientes (desvío 25%); bandas 50/75/95% que se ensanchan en la fase de crecimiento (domina el lazo R de boca a boca) y se angostan al saturar. Advertencia: muestrear independientemente no es realista si el modelo está calibrado; los parámetros están correlacionados (Ford 1990). Para modelos grandes, muestreo eficiente tipo hipercubo latino. (pp. 42-43)
- En Vensim: sensibilidad = Sensitivity/SyntheSim; Monte Carlo con distribuciones RANDOM_NORMAL en el control de sensibilidad; optimización/ANT con Optimize (payoff que maximiza lo absurdo); DT = TIME STEP; método = Euler vs. RK4; switches con IF THEN ELSE o multiplicadores 0/1; shocks con STEP y PULSE.

## Reglas prácticas y errores comunes

### Preguntas que el usuario debería hacer (Tabla 21-1, p. 8)
- **Propósito, adecuación y frontera**: ¿cuál es el propósito? ¿lo importante es endógeno? ¿qué queda exógeno o afuera, y se excluyó algo solo por falta de datos? ¿cuál es el horizonte temporal y se endogeneizó lo que cambia en ese horizonte? ¿la agregación es coherente con el propósito?
- **Estructura física y de decisión**: ¿se respeta la conservación de materia? ¿ecuaciones dimensionalmente consistentes sin factores truchos? ¿estructura de stocks y flujos explícita? ¿se representa el desequilibrio o se supone equilibrio permanente? ¿hay demoras, restricciones y cuellos de botella? ¿se supone gente perfectamente racional y optimizadora, o se consideran límites cognitivos, realidades organizacionales, motivos no económicos y políticos? ¿las decisiones simuladas usan la información que los decisores reales tienen, con sus demoras, distorsiones y ruido?
- **Robustez y sensibilidad**: ¿es robusto ante entradas y políticas extremas? ¿las recomendaciones cambian ante variaciones plausibles de parámetros, agregación y frontera?
- **Pragmática y política**: ¿está documentado y disponible? ¿puedo correrlo yo? ¿qué datos se usaron? ¿cómo se construyó confianza, hubo revisión de críticos y terceros? ¿es reproducible, hay add-factoring? ¿cuánto cuesta correrlo, alcanza el presupuesto para sensibilidad? ¿cuánto lleva revisarlo? ¿lo opera quien lo diseñó o terceros? ¿qué sesgos y agendas hay?

### Pautas de documentación (Tabla 21-2, p. 12)
- Resultados totalmente replicables por terceros solo con la documentación escrita; modelo disponible (público si es académico/política pública; para todo el equipo cliente, incluidos críticos, si es empresarial).
- Escribir para una audiencia y con estándares profesionales; documentar supuestos (estructura, frontera, parámetros, fuentes de datos, fundamento), no solo listar ecuaciones.
- Organizar por subsistema: diagrama estructural y luego ecuaciones en orden lógico (no alfabético).
- Nombres descriptivos (no siglas): "Inicio de producción = Mano de obra × Jornada × Productividad" en vez de "PS = L·W·P".
- Para cada ecuación: nombre completo, unidades, fundamento y función de la formulación, fuente de parámetros/datos.
- Unidades para cada variable y parámetro; consistencia dimensional total.
- Plan de sucesión: que otros puedan entender, correr y modificar el modelo sin preguntar.

### Los 12 tests (Tabla 21-4, pp. 15-17) — checklist detallado

**1. Adecuación de frontera** (pp. 15, 17-19)
- Propósito: ¿los conceptos importantes para el problema son endógenos? ¿cambia el comportamiento o las recomendaciones al relajar supuestos de frontera?
- Procedimiento: (a) Establecer la frontera con diagrama de frontera (endógenas/exógenas/excluidas) y diagramas de subsistemas; si el modelador no los da, construirlos inspeccionando ecuaciones. (b) Buscar todas las entradas exógenas en las ecuaciones y confirmar que la lista esté completa. (c) Recordar que toda constante es exógena y puede variar en el horizonte: revisar cuáles deberían ser variables. (d) Identificar realimentaciones omitidas relevantes para el propósito vía entrevistas, expertos, literatura, archivo, experiencia directa. (e) Formular una hipótesis dinámica de cómo cambiaría la dinámica al incluirlas. (f) Agregar la estructura y examinar comportamiento en caso base y en amplio rango de sensibilidad. (g) Regla de decisión: si cambia significativamente el comportamiento o las políticas, se incluye obligatoriamente; si no, se puede omitir (modelo más chico) o retener si aumenta la confianza del cliente.
- Herramientas: diagramas de frontera, subsistemas, causales, stocks y flujos; talleres; volver endógenas constantes y exógenas y repetir sensibilidad y análisis de políticas.

**2. Evaluación de estructura** (pp. 15, 19-22)
- Propósito: ¿la estructura es coherente con el conocimiento descriptivo del sistema? ¿agregación adecuada? ¿respeta leyes físicas (conservación)? ¿las reglas de decisión capturan el comportamiento real de los actores?
- Qué buscar: almuerzos gratis; inconsistencias; supuestos irreales sobre disponibilidad, flexibilidad y costo de recursos; externalidades y efectos secundarios que deberían ser endógenos; costos y beneficios completos de las acciones (aunque la contabilidad real no los registre); stocks que pueden volverse negativos; salidas sin control de primer orden; supuestos de equilibrio permanente.
- Herramientas: diagramas de estructura de políticas (revelan las señales de información de cada decisión), inspección de ecuaciones (heurísticas de cada punto de decisión), tests de modelo parcial de racionalidad intencional, experimentos de laboratorio sobre cómo deciden las personas, submodelos desagregados comparados con la formulación agregada (si la desagregación no cambia resultados relevantes, se conserva la versión simple).

**3. Consistencia dimensional** (pp. 15, 22)
- Propósito: ¿cada ecuación es dimensionalmente consistente sin parámetros sin significado real?
- Procedimiento: asignar unidades a cada variable mientras se construye (no después); correr el chequeo automático (en Vensim: Units Check); pero pasar el chequeo no basta: inspeccionar ecuaciones buscando factores de escala arbitrarios. Señales sospechosas: parámetros con nombres sin sentido, combinaciones raras de unidades (p. ej. widgets²/$/mes³), parámetros no adimensionales con valor 1.
- Debe ser de los primeros tests; un error de unidades puede ser un tipeo, un cociente invertido o una constante de tiempo faltante, pero a menudo revela mala comprensión de la estructura.

**4. Evaluación de parámetros** (pp. 15, 22-25)
- Propósito: ¿los valores son coherentes con el conocimiento descriptivo y numérico? ¿todo parámetro tiene contraparte real?
- Procedimiento: primero asegurar que cada constante y variable tenga significado real claro; luego elegir estimación estadística o judgmental (en la práctica se combinan: el conocimiento acota rangos, la estadística chequea lo judgmental). Cuidado con MCO en modelos dinámicos: falla con colinealidad, autocorrelación (realimentación) y heterocedasticidad; alternativas: máxima verosimilitud, MCG, filtro de Kalman; elegir el método más simple apropiado. En modelos grandes, no estimar todo simultáneamente (subidentificación). Usar estimación de modelo parcial y submodelos desagregados. No usar significancia estadística como criterio de inclusión.

**5. Condiciones extremas** (pp. 16, 25-28)
- Propósito: ¿cada ecuación tiene sentido con entradas extremas? ¿el modelo responde plausiblemente ante políticas, shocks y parámetros extremos?
- Procedimiento A (inspección): para cada regla de decisión (ecuación de flujo) preguntar si la salida es factible con cada entrada en su máximo y su mínimo (0 e infinito), y también con todas a la vez en extremo.
- Procedimiento B (simulación): switches que anulan variables, entradas STEP y PULSE; ejemplos: retirar todos los trabajadores (producción debe ir a cero de inmediato), multiplicar el precio por mil millones (demanda debe ir a cero). Ante comportamiento implausible, rastrear la ecuación responsable.
- Principios físicos a chequear: sin inventario no hay envíos; sin mano de obra no hay producción; los stocks reales no son negativos; la demanda cae a cero con precio suficientemente alto.
- Que el modelo replique bien la historia es irrelevante si falla este test, porque las políticas buscan llevar al sistema fuera del rango histórico.

**6. Error de integración** (pp. 16, 28-30)
- Propósito: ¿los resultados son sensibles al paso de tiempo o al método numérico?
- Procedimiento: cortar el DT a la mitad y volver a correr; repetir hasta que los resultados no cambien de modo relevante; correr con métodos alternativos (Euler, Runge-Kutta). Debe ser el primer test de simulación, porque si falla todo resultado carece de sentido.
- Regla: el DT es un artefacto numérico, no un rasgo de la realidad; ninguna regla de decisión puede depender de DT (ver ejercicio 4 con Tareas/DT).

**7. Reproducción de comportamiento** (pp. 16, 30-36)
- Propósito: ¿reproduce cualitativa y cuantitativamente el comportamiento de interés? ¿genera endógenamente los síntomas que motivaron el estudio? ¿los distintos modos observados? ¿frecuencias y relaciones de fase entre variables?
- Procedimiento: métricas punto a punto (R², MAE, MAPE, RMSE, Theil); métodos en dominio del tiempo (autocorrelación, correlación cruzada) y frecuencia (análisis espectral; Barlas); comparación cualitativa (modos, forma, asimetrías, amplitudes y fases relativas, eventos inusuales); respuesta a entradas de prueba, shocks y ruido. Siempre graficar simulado y real juntos.
- Advertencias: cuanto más forzado por entradas exógenas históricas está el modelo, más ajuste punto a punto cabe exigir; si es sensible al ruido o dependiente de la trayectoria, exigir modos de comportamiento, no puntos. El ajuste nunca prueba que el modelo sea correcto. Uso correcto: señalar al cliente todos los lugares donde NO ajusta; discutir cada discrepancia; las importantes obligan a revisar el modelo hasta acordar que lo restante no importa al propósito. Prohibido introducir fudge factors o exógenas cuya única función sea mejorar el ajuste histórico.

**8. Anomalías de comportamiento** (pp. 16, 36-37)
- Propósito: ¿aparece comportamiento anómalo al borrar o cambiar un supuesto? Si sí, hay evidencia de que la relación importa (útil cuando los datos no permiten estimarla).
- Procedimiento: loop knockout (tiempo de ajuste → infinito, demoras de información → infinito, f(x) → 1); especialmente combinado con condiciones extremas, porque hay lazos inactivos en operación normal que dominan en situaciones inusuales; reemplazar estructuras de desequilibrio por supuestos de equilibrio (eliminar demoras de percepción y materiales) y ver si el comportamiento se vuelve implausible (Senge: inversión basada solo en pronóstico de pedidos, suponiendo inventarios en equilibrio).

**9. Miembro de familia** (pp. 16, 37-38)
- Propósito: ¿con otros parámetros reproduce el comportamiento de otras instancias del mismo tipo de sistema?
- Procedimiento: calibrar a la mayor variedad posible de sistemas relacionados. Cuanto más diversas las instancias, más general la teoría. Sospechar de modelos que solo pueden generar un único modo (p. ej. Bass: solo curva S, aunque muchas innovaciones fracasan u oscilan).

**10. Comportamiento sorpresa** (pp. 16, 38-39)
- Propósito: ¿genera comportamiento antes no observado o no reconocido que luego se verifica en el sistema real? ¿anticipa la respuesta a condiciones nuevas?
- Procedimiento: llevar registro completo y fechado de las simulaciones (cuaderno de laboratorio); mirar todas las variables, no solo los indicadores principales; rastrear el origen de todo comportamiento inesperado; resolver toda discrepancia entre modelo y comprensión del sistema (puede estar mal el modelo formal o el mental); documentar los modelos mentales del cliente antes de empezar para combatir el sesgo retrospectivo. No requiere predecir eventos puntuales: el valor está en sugerir qué mirar.

**11. Análisis de sensibilidad** (pp. 17, 39-43)
- Propósito: ¿cambian significativamente los valores numéricos, los modos de comportamiento o las implicancias de política cuando se varían parámetros, frontera y agregación dentro del rango plausible de incertidumbre?
- Procedimiento: (a) identificar el rango plausible de cada parámetro y relación no lineal; (b) testear en un rango al menos el doble; (c) univariado y multivariado; (d) priorizar los parámetros a la vez muy inciertos e influyentes (los que tienen poco efecto o ninguna incertidumbre no hace falta testearlos); (e) mejor/peor caso; (f) Monte Carlo con bandas dinámicas; (g) métodos analíticos (linealización, estabilidad local y global); (h) optimización para buscar parámetros que generen resultados implausibles o inviertan políticas (ANT); (i) repetir los tests de frontera y agregación. Los modelos suelen ser mucho más sensibles a supuestos de frontera, agregación y reglas de decisión que a valores numéricos. Las combinaciones no lineales no suman: la sensibilidad exhaustiva es imposible.

**12. Mejora del sistema** (pp. 17, 43-45)
- Propósito: ¿el proceso de modelado cambió el sistema para mejor? Requiere que se identifiquen políticas, se implementen y el desempeño efectivamente mejore.
- Procedimiento: evaluación prospectiva (definir con el cliente desde el inicio cómo se sabrá si el proyecto tuvo éxito, y presupuestar la evaluación); múltiples fuentes de datos (creencias y actitudes, conducta, políticas formales, desempeño; con protocolos de entrevista y encuestas); diseño experimental en lo posible (grupos tratamiento/control, asignación aleatoria, mediciones pre/post, experimentos naturales, observadores académicos neutrales). Dificultades: demoras largas, confusores, una mejora puede deberse a otras causas y un empeoramiento podría haber sido peor sin la política. Evitar la "prueba por anécdota".

### Otras reglas
- Los modelos rara vez fallan por la técnica de regresión o por mal ajuste; fallan por no preguntar por la adecuación al propósito, violar leyes físicas, frontera angosta, supuestos ocultos o no incluir a los interesados. (p. 46)
- Testear sobre la marcha, desde el inicio; abrir el proceso a la mayor cantidad de gente posible; el cliente debe ser socio para que cambien sus modelos mentales. (pp. 46-47)
- Desconfiar de precisión engañosa y de quien afirma que el buen ajuste "valida" el modelo. (p. 35)
- Desconfiar si te piden usar un modelo para confirmar un resultado predeterminado (cita de Oreskes et al.). (p. 6)

## Ejemplos y casos del texto
- Galileo/torre de Pisa y martillo-pluma del Apolo 15: falsación y rescate por hipótesis auxiliares (fricción del aire). (pp. 3-4)
- Urano/Neptuno vs. epiciclos ptolemaicos: hipótesis auxiliar fértil vs. blindaje. (pp. 4-5)
- Inflación cósmica y materia faltante; homo economicus: núcleos no refutables. (p. 5)
- Roswell: cosmovisión inmune a la evidencia. (p. 6)
- Revisión de Meadows y Robinson de 9 modelos de política: métodos desalineados, documentación pobre, supuestos absurdos. (p. 7)
- Replicaciones en economía (Hubbard y Vetter; Dewald et al. en JMCB): casi no hay replicación y los errores son comunes. (pp. 11-13)
- Simulaciones de la GAO para el Congreso: una consultora había ajustado a mano una tasa de interés del 34% a 7% (add-factoring); DRI admitía 60% modelo/40% juicio. (p. 13)
- NAFTA: 14 de 19 modelos ignoraban flujos de inversión; el único que los endogeneizó halló pérdida de empleo en EE.UU. → test de frontera. (pp. 18-19)
- Río Pecos: modelo hidrológico que requería agua fluyendo río arriba → violación de conservación. (p. 20)
- Programación lineal del mercado de cuero que "convertía el cuero en vacas" → decisiones irreversibles revertidas. (p. 20)
- Andersen y Sturis: inventario negativo por falta de control de primer orden. (pp. 20-21)
- Modelo de recuperación económica tras guerra nuclear: equilibrio permanente y almuerzos gratis (capital óptimo en 2 años); reformulado por Sastry et al. mostró colapso en cascada. (pp. 21-22)
- Oliva: banca minorista; normas de calidad que bajan rápido y nunca suben (constante de ajuste ascendente infinita) por falta de medición de satisfacción → estimación de variables blandas. (pp. 24-25)
- Homer: submodelo estocástico de servicio técnico para validar la agregación y derivar la función de efecto del entrenamiento cruzado. (p. 25)
- Departamento de Energía (1979): al eliminar toda la energía, el PBI del modelo keynesiano subía (bajaban importaciones) → condiciones extremas. (pp. 26-27)
- Tsembaga (Kampmann): el DT de 1 año actuaba como parámetro de duración de la guerra; con DT chico desaparecían los ciclos de fiesta-guerra; reformulado, se recuperaron. (pp. 29-30)
- Pena de muerte (Leamer): según qué variables de control, una ejecución disuade 29 homicidios o agrega 12 → fragilidad ante frontera. (p. 36)
- Senge: inversión de capital con supuesto de equilibrio → anomalía. (p. 37)
- Urban Dynamics, modelo de commodities (pulpa, cobre, cacao, ciclos de cerdos y ganado), difusión de tecnologías médicas de Homer (marcapasos, fracasos, antibiótico fluctuante) → miembro de familia. (pp. 37-38)
- Eddington/relatividad; Forrester y el fabricante de autopartes que perdía participación más rápido en recesiones por aversión al inventario → comportamiento sorpresa. (pp. 38-39)
- Difusión de nuevo producto: mejor/peor caso y Monte Carlo para planificar capacidad. (pp. 41-43)
- WORLD3 con ANT (Miller): alta sensibilidad numérica, baja de modo (sigue overshoot y colapso). (p. 43)
- Aseguradora (Cavaleri y Sterman): cambió modelos mentales y políticas, pero sin diseño de evaluación no se pudo probar mejora del desempeño. (p. 45)

## Aplicación a DiagnoSim
Usar los 12 tests como checklist obligatorio para cada modelo Vensim de clínica de imágenes:

1. **Frontera**: armar tabla endógenas/exógenas/excluidas. Candidatas a endogeneizar si el propósito lo pide: tasa de ausentismo (depende de la demora hasta el turno), demanda derivada por médicos (depende de la reputación/demora de informes), rotación de técnicos (depende de la presión de trabajo), reprogramaciones (dependen de fallas de equipos y sobrecarga). Constantes sospechosas que en el horizonte varían: productividad de informantes, tiempo por estudio, disponibilidad de equipos. Preguntar: ¿se excluyó la "calidad del informe" o el "burnout" solo por no tener datos? Omitir = efecto cero.
2. **Estructura**: cadena de stocks conservativa: Pacientes en lista de espera de turno → Turnos agendados → Pacientes en sala de espera → Estudios realizados pendientes de informe → Informes pendientes de entrega → Entregados; ausentes y reprogramados deben salir y volver explícitamente (sin crear ni perder pacientes). Sin almuerzos gratis: estudios realizados requieren equipo + técnico disponibles; informes requieren horas de médico. Detectar supuestos de equilibrio (p. ej. "informes = estudios del día").
3. **Unidades**: pacientes, estudios/día, informes/hora, horas-equipo/día, técnicos, minutos/estudio; activar Units Check y revisar a mano parámetros de valor 1 con unidades raras.
4. **Parámetros**: duración por modalidad (RX, eco, TC, RM), tasa de ausentismo, tiempo de informe por modalidad, horas operativas: estimar desde el HIS/RIS (numéricos), protocolos y agenda (escritos) y entrevistas a admisión/técnicos/informantes (mentales). Calibrar submodelos con estimación de modelo parcial (p. ej. alimentar la regla de "horas extra de informantes" con backlog histórico).
5. **Condiciones extremas**: 0 técnicos → 0 estudios; equipo de RM fuera de servicio → estudios de RM = 0 y la lista crece; demanda ×1000 → atención limitada por capacidad, nunca stocks negativos; 0 médicos informantes → informes pendientes se acumulan, entregas = 0; ausentismo 100% → sala vacía y estudios 0. Implementar salidas con `MIN(capacidad, stock/tiempo mínimo)`.
6. **Error de integración**: con TIME STEP 0,25 día vs 0,125 y Euler vs RK4; no usar `Stock/TIME STEP` en reglas de decisión.
7. **Reproducción de comportamiento**: comparar demora hasta turno, backlog de informes y estudios/día contra datos; calcular MAE/Media (no MAPE si hay días con 0) y Theil; interpretar estacionalidad semanal como ciclo (sistemático solo si el propósito la incluye). Listar dónde no ajusta.
8. **Anomalías / knockout**: anular el lazo de horas extra de informantes (tiempo de ajuste ≈ 1e9) o el lazo de ausentismo por demora (efecto = 1) y ver si aparece comportamiento implausible; reemplazar demoras de percepción del backlog por percepción instantánea.
9. **Familia**: el mismo modelo, reparametrizado, debería representar una clínica chica solo-RX/eco y un centro grande con TC/RM, o sede con/sin turnos web.
10. **Sorpresa**: registrar fechado cada corrida; documentar antes del modelado qué cree la dirección (p. ej. "más equipos reducen la demora") para comparar después; investigar resultados contraintuitivos (p. ej. agregar un tomógrafo empeora la demora de entrega porque el cuello es el informe).
11. **Sensibilidad**: variar ausentismo, tiempos por estudio y productividad de informantes al doble del rango plausible; distinguir sensibilidad numérica (cuánta espera) de modo (¿aparece oscilación de backlog?) y de política (¿sobreturnos siguen siendo convenientes?). Mejor/peor caso y Monte Carlo para dimensionar capacidad.
12. **Mejora del sistema**: definir de antemano KPIs (días hasta turno, tiempo de entrega de informe, tasa de ausentismo, horas extra) y si es posible comparar sedes con y sin la política (grupo control).
- Adicional: documentar por subsistema (Agenda/Admisión, Estudios/Equipos, Informes, Entrega, Personal) con nombres descriptivos, unidades y fuente de cada parámetro; operar en modo reflexivo mostrando al cliente las limitaciones; nunca add-factoring.

## Ver también
- morecroft-strategic-modelling-cap03 (anomalía de oferta negativa y consistencia dimensional en el modelo de droga y crimen)
- sterman-business-dynamics-cap06-stocks-and-flows, sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows (stocks no negativos, conservación)
- sterman-business-dynamics-cap05-guidelines-causal-loop-diagrams
- sterman-business-dynamics-cap03 (proceso de modelado, propósito, frontera)
- merrit-2010-mental-models-part-I, merrit-2010-mental-models-part-II (modelos mentales vs. formales)
- senge-quinta-disciplina-cap17
