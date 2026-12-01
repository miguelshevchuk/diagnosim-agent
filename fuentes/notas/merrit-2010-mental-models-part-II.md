---
fuente: merrit-2010-mental-models-part-II
autor: Jeremy Merritt (isee systems)
obra: The Systems Thinker, Vol. 21, N.º 9 (noviembre 2010)
capitulo: "What Are 'Mental Models'? Part 2"
paginas_pdf: 5
---
# ¿Qué son los modelos mentales? (Parte 2)

## Resumen
Continúa la parte 1: los modelos mentales son dinámicos (se pueden "reproducir" hacia adelante o atrás y con supuestos alternativos), pero la memoria de trabajo es muy limitada, por lo que los sistemas complejos requieren computadoras. Lo que hace útil a un modelo no son sus resultados sino su capacidad de explicarlos; los modelos "caja negra" generan poca confianza y comprensión. Presenta los bloques de STELLA/iThink (stock, flujo, conector, conversor), cómo forman lazos reforzadores y balanceadores, y construye un modelo depredador-presa (lince-liebre) que, partiendo del equilibrio dinámico, empieza a oscilar al introducir caza de linces, explicando la oscilación por la alternancia de dominancia de lazos. (pp. 1-4; revista pp. 7-10)

## Conceptos clave
- **Modelos mentales dinámicos**: no son estáticos; se simulan a distintos desenlaces muchas veces cambiando supuestos, como un reproductor de video mejorado. (p. 1)
- **Simulación mental y decisión**: evaluar qué puede pasar bajo distintas condiciones informa la decisión. (p. 1)
- **Límite de la memoria de trabajo**: Miller (1956), "siete más o menos dos" objetos simultáneos; análoga a la RAM; poco espacio para procesamiento complejo (contraste: escena de la hornalla vs. tablero de ajedrez). (p. 1)
- **Computadoras como ayuda**: simulan sistemas complejos más rápido y de forma más confiable que la mente. (p. 1)
- **Utilidad de un modelo**: radica en poder explicar los resultados, no solo producirlos o predecir. (p. 1)
- **Caja negra**: modelo que da respuestas sin explicar cómo; la gente rara vez confía en él y genera poca comprensión. (pp. 1-2)
- **Modelo estructurado como marco explicativo**: permite hacer preguntas útiles que se responden experimentando (simulando), lo cual profundiza la comprensión: un lazo de aprendizaje que se acelera con modelos explicativos y simulables. (p. 2)
- **Por qué cuesta entender sistemas dinámicos**: no linealidad, demoras y lazos en competencia; por eso abundan debates y desconfianza, y las propuestas públicas se presentan sin explicar cómo cambiarían el comportamiento del sistema. (p. 2)
- **Stock**: acumulación (bañera); se llena y vacía; puede ser agua, dinero, personas, enojo, motivación; rectángulo en STELLA. (p. 2)
- **Flujo**: agrega o resta al stock (la canilla, el desagüe). (p. 2)
- **Nubes**: fuentes o sumideros infinitos fuera de la frontera del sistema. (p. 2)
- **Conector**: flecha que indica dependencia entre partes. (p. 2)
- **Conversor**: contiene constantes o expresiones que modifican otras partes (p. ej. tasa de natalidad). (p. 2)
- **Realimentación**: permite que los sistemas "se gobiernen solos"; difícil de simular mentalmente, fácil de construir con stocks y flujos. (p. 2)
- **Lazo balanceador = "goal-seeking"**: el stock se estabiliza cuando se alcanza la meta. (p. 3)
- **Dominancia de lazos**: al principio domina el reforzador (crecimiento), luego toma el control el balanceador (amortigua); en equilibrio siguen ocurriendo nacimientos, pero igualan a las muertes. (p. 3)
- **Equilibrio dinámico**: niveles constantes con flujos activos iguales (bañera con canilla y desagüe al mismo caudal). Partir de él facilita reconocer cambios al experimentar. (p. 3)
- **Entender la oscilación vale más que los números**: permite identificar las estructuras que la causan y mejorar los modelos mentales futuros. (p. 4)

## Estructuras, diagramas y fórmulas
- **Población con nacimientos** (figuras p. 2): `Población = INTEG(Nacimientos − Muertes)`; `Nacimientos = Población × tasa de natalidad` → lazo R, crecimiento exponencial. Con nacimientos constantes, crecimiento lineal. Las muertes dependen de la población y de una tasa que sube con la densidad → lazo B que limita el crecimiento. Ver figuras en p. 2.
- **Modelo de linces aislado** (p. 3): nacimientos (R) y muertes (B) cuya fracción aumenta al escasear recursos → crecimiento en S hasta un nivel sostenible (capacidad de carga). En Vensim: `Muertes de linces = Linces × Fracción de muerte`, con `Fracción de muerte = Lookup(Densidad)`.
- **Acoplamiento lince-liebre** (p. 3): Linces → muertes de liebres (depredación); stock de Liebres → densidad de liebres → fracción de muerte de linces (lookup). Dos sistemas poblacionales, cada uno con su R y su B, interdependientes. Ver figura en p. 3.
- **Experimento de caza** (pp. 3-4): partir del equilibrio dinámico; nueva salida "linces cazados" desde el año 10 (100 y luego 500 linces). En Vensim: `Caza = STEP(100, 10)` o `PULSE`. Resultado: oscilación desde el momento del shock.
- **Secuencia causal de la oscilación** (Figs. 1-3, p. 4): (1) menos linces → crecen las liebres (su B se debilita) y, con comida abundante, el R de nacimientos de linces domina; (2) cuando los linces superan el nivel previo, comen liebres más rápido de lo que se reproducen → pico y caída de liebres; (3) los linces siguen creciendo unos años hasta que, sin liebres suficientes, su B domina y mueren rápido; la caída de linces actúa como la caza original y reinicia el ciclo de sobrepaso y colapso. Ver Figuras 1-3 en p. 4.
- **Lotka-Volterra**: par de ecuaciones diferenciales no lineales de depredador-presa; el mismo comportamiento oscilatorio se observa en sistemas económicos. (p. 4)

## Reglas prácticas y errores comunes
- Inicializar el modelo en equilibrio dinámico antes de experimentar: cualquier cambio de comportamiento es atribuible a la intervención. (p. 3)
- Preferir modelos que expliquen (estructura visible) sobre cajas negras; la explicación genera confianza y aprendizaje. (pp. 1-2)
- Explicar el comportamiento rastreándolo hasta la dominancia de los lazos, no solo describir curvas. (p. 4)
- Formular preguntas de seguimiento como experimentos (cazar liebres en vez de linces, cómo frenar la oscilación, agregar la restricción de comida de las liebres). (p. 4)
- Construir modelos uno mismo enseña más sobre los propios modelos mentales que solo usarlos. (p. 4)
- Consejo de equipo: buscar variables que suben y bajan en la organización (motivación, ventas, avance de metas) e identificar los lazos B que las limitan. (p. 1)

## Ejemplos y casos del texto
- Niño cerca de la hornalla con desenlaces alternativos (padre que lo rescata, resbalón): simulación con supuestos cambiados. (p. 1)
- Tablero de ajedrez y Deep Blue: límite de la memoria de trabajo. (p. 1)
- Debates sobre crisis económica, reforma de salud y cambio climático: dificultad de los sistemas dinámicos. (p. 2)
- Modelo de población (nacimientos/muertes): R exponencial y B limitante. (p. 2)
- Registros de pieles de la Hudson Bay Company (desde 1845): lince y liebre, oscilación depredador-presa. (pp. 3-4)

## Aplicación a DiagnoSim
- **Bloques**: stocks = pacientes en lista, pacientes en sala, estudios sin informar, informes sin entregar; flujos = agendamiento, admisión, realización, informe, entrega, ausencias, reprogramaciones; conversores = minutos por estudio, fracción de ausentismo, productividad; nubes = demanda externa y pacientes que se van de la frontera.
- **Equilibrio dinámico inicial**: arrancar con demanda = capacidad (llegadas = estudios realizados = informes = entregas) para que shocks (rotura de RM, campaña de screening, licencias de informantes) se vean limpios; implementar shocks con `STEP`/`PULSE`.
- **Dominancia de lazos**: explicar al usuario por qué la lista crece y luego se estabiliza (B: más espera → más ausentismo/abandono → menos demanda efectiva) o por qué oscila (corrección con demora en horas extra o contratación de técnicos que sobrecorrige).
- **Análogo depredador-presa**: backlog de informes y horas extra de informantes: backlog alto → más horas extra (con demora) → backlog baja → se recortan horas → backlog vuelve a crecer: posible oscilación.
- **Evitar caja negra**: el agente debe acompañar cada resultado con la explicación estructural (qué lazo domina y por qué).

## Ver también
- merrit-2010-mental-models-part-I
- morecroft-strategic-modelling-cap03 (stocks, flujos, conversores, formulación)
- sterman-business-dynamics-cap21 (tests: arranque en equilibrio, shocks STEP/PULSE, loop knockout)
- 09-estructuras-dinamicas-fundamentales, 06-retroalimentacion
- meadows-2009-thinking-in-systems-cap01-02
