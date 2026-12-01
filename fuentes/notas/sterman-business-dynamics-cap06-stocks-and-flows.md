---
fuente: sterman-business-dynamics-cap06-stocks-and-flows
autor: John D. Sterman
obra: Business Dynamics. Systems Thinking and Modeling for a Complex World (Irwin/McGraw-Hill, 2000)
capitulo: 6 - Stocks and Flows (Stocks y flujos)
paginas_pdf: 41 (contenido en pp. 1-40; p. 41 vacía). Numeración del libro: p. PDF + 190 (pp. 191-230)
---
# Stocks y flujos: definición, notación, identificación y mapeo

## Resumen
El capítulo presenta el segundo concepto central de la dinámica de sistemas junto con la retroalimentación: la distinción entre stocks (acumulaciones, estados) y flujos (tasas que los modifican). Define la notación gráfica (rectángulo, tubería, válvula, nube), su equivalencia exacta con una ecuación integral/diferencial y la función INTEGRAL(). Da herramientas para identificar stocks (test de la instantánea, unidades de medida), explica conservación de material vs. información, sistemas determinados por el estado, auxiliares, y la regla de que un stock solo cambia por sus flujos. La segunda mitad trata cómo mapear redes de stocks y flujos: cuándo mostrarlas en un diagrama causal, cómo elegir el nivel de agregación (serial y paralela) y cómo fijar el límite del modelo "desafiando las nubes", con casos de construcción de plantas de celulosa y reciclaje de autos.

## Conceptos clave
- **Stock (acumulación, nivel, estado)**: cantidad que se acumula en el tiempo; caracteriza el estado del sistema y genera la información en la que se basan las decisiones. Da inercia y memoria, crea demoras y desacopla flujos, originando dinámicas de desequilibrio. (p. 1-2; libro p. 191-192)
- **Flujo (tasa, rate)**: velocidad a la que un stock cambia; entradas suman, salidas restan. (p. 2)
- **Confusión stock/flujo**: no distinguirlos (p. ej., déficit fiscal = flujo; deuda = stock) lleva a subestimar demoras, a miopía de corto plazo y a resistencia a las políticas. (p. 2)
- **Notación gráfica** (Forrester 1961): rectángulo = stock; tubería con flecha hacia el stock = entrada; tubería saliendo = salida; válvula = regulador del flujo; nube = fuente o sumidero. (p. 2-3; fig. 6-1)
- **Fuentes y sumideros (nubes)**: stocks fuera del límite del modelo; se suponen de capacidad infinita y nunca restringen los flujos. Cualquier flujo no dibujado se asume cero. (p. 2, 32)
- **Metáfora hidráulica / bañera**: el contenido de la bañera es lo que entró por la canilla menos lo que salió por el desagüe. (p. 3-4)
- **Equivalencia de representaciones**: bañera, diagrama de stocks y flujos, ecuación integral y ecuación diferencial contienen exactamente la misma información; de una se puede construir cualquiera de las otras. (p. 4; fig. 6-2)
- **Cuatro razones por las que los stocks generan dinámica** (Mass 1980): (1) caracterizan el estado y son base de la acción; (2) dan inercia y memoria (acumulan eventos pasados; solo cambian vía flujos; también son stocks las creencias y memorias); (3) son la fuente de las demoras (toda demora contiene un stock de material "en tránsito"; también las demoras de percepción/medición implican stocks); (4) desacoplan flujos y generan desequilibrio. (p. 5-7)
- **Equilibrio como propiedad emergente**: si dos actividades acopladas están controladas por distintos decisores, usan distintos recursos o sufren distintos shocks, debe existir un buffer entre ellas; si se alcanza o no el equilibrio no puede suponerse, emerge de la interacción de los lazos. (p. 7)
- **Terminología por disciplina** (tabla 6-1): matemática/ingeniería: integrales, variables de estado vs. derivadas; química: reactivos vs. tasas de reacción; manufactura: buffers/inventarios vs. throughput; economía: niveles vs. tasas; contabilidad: balance vs. estado de resultados/flujo de fondos; fisiología: compartimentos vs. tasas de difusión; epidemiología: prevalencia vs. incidencia/mortalidad. (p. 7-8)
- **Unidades de medida**: si el stock está en "unidades", sus flujos deben estar en "unidades/período". El período es arbitrario pero debe ser consistente en todo el modelo. Un flujo es un valor instantáneo: "1200 por día" equivale a "50 por hora". (p. 8-9)
- **Test de la instantánea (snapshot test)**: imaginar que se congela el sistema en una foto; lo que se puede contar o medir en la foto (incluidos estados psicológicos) son stocks; lo que no (velocidades de cambio) son flujos. (p. 9)
- **Stocks intangibles**: precio (permanece vigente hasta que se cambia), expectativa de tasa de pedidos, percepción de inventario, moral, inflación esperada, creencias. La expectativa de una tasa es un stock con unidades de tasa (widgets/semana) y su flujo de actualización tiene unidades (widgets/semana)/semana. (p. 9-11)
- **Convención de signo de los flujos**: cualquier flujo puede tomar valores positivos o negativos; la dirección de la flecha define el sentido positivo. Una entrada negativa resta; una salida positiva resta. (p. 10)
- **Conservación**: el contenido de las redes de stocks y flujos se conserva: lo que entra a un stock queda allí hasta que sale, y al pasar de un stock a otro, uno pierde exactamente lo que el otro gana. La información sobre un stock, en cambio, no se conserva ni se agota al usarla. (p. 11)
- **Stocks de información conservada**: las cuentas a cobrar son un registro de facturas (información), medidas en $, pero conservadas: no se pueden vender dos veces. (p. 11-12; fig. 6-4)
- **Sistema determinado por el estado (state-determined)**: los stocks solo cambian por sus flujos y los flujos dependen de los stocks (más constantes y variables exógenas). El sistema es una red de stocks y flujos acoplados por retroalimentación de información. (p. 12-14; fig. 6-5, 6-6)
- **Constantes**: stocks que cambian tan lento que se consideran fijos en el horizonte del modelo. **Variables exógenas**: stocks que se decidió no modelar; quedan fuera del límite. (p. 12)
- **Variables auxiliares**: funciones intermedias de stocks, constantes y exógenas; no son stocks ni flujos. Matemáticamente eliminables, pero esenciales para claridad y para asignar polaridades sin ambigüedad. Regla: una idea principal por ecuación. (p. 12-13; fig. 6-7)
- **Los stocks cambian solo a través de sus flujos**: no puede haber un enlace causal que entre directamente a un stock. (p. 14-16; fig. 6-8)
- **Tiempo continuo**: en DS el tiempo se trata como continuo; la simulación lo discretiza en pasos (dt) que deben ser suficientemente pequeños para que los resultados no dependan de ellos (reducir dt a la mitad no debe cambiar conclusiones). En modelos de tiempo discreto, el intervalo es una demora mínima irreducible en cada lazo. (p. 16, nota 1)
- **Flujos instantáneos no medibles**: ningún flujo puede medirse instantáneamente; todo dato de tasa es un promedio sobre un intervalo pasado (PBI trimestral, ventas mensuales, velocímetro). Las demoras de medición/reporte pueden afectar fuertemente la estabilidad. (p. 17)
- **Flujos continuamente divisibles vs. cuantizados**: casi todos los flujos son discretos (personas, barcos), pero suele ser aceptable aproximarlos como continuos (FTE, personas fraccionarias); el error es menor que el error de medición. Si el propósito exige seguir individuos (colas, optimizar cajas), conviene modelo discreto/estocástico. La elección depende del propósito. (p. 17-18)
- **Elección de enfoque**: cualquier herramienta que se elija debe permitir incluir las retroalimentaciones relevantes; p. ej., en colas la tasa de llegada no es exógena: la gente abandona o no entra si la fila es larga (balking), un lazo negativo potente. (p. 18)
- **Nivel de agregación**: cantidad de categorías/stocks internos representados. **Límite (boundary)**: cuán aguas arriba y aguas abajo se representan los flujos. (p. 23)
- **Desagregación serial**: dividir un stock en etapas sucesivas (p. ej., WIP en fabricación de partes, ensamble, prueba); la suma sigue siendo el WIP total y se ven más cuellos de botella. (p. 23-24; fig. 6-11)
- **Desagregación paralela**: cadenas separadas para actividades simultáneas (motores, chasis, autos), cada una con sus unidades; se acoplan por tasas de uso y por restricciones de disponibilidad (si un buffer llega a cero, se detiene el ensamble). Se pueden usar arreglos (arrays/subscripts). (p. 25-26; fig. 6-12)
- **Tiempo de residencia**: tiempo medio entre que un ítem entra y sale de un stock; criterio central para agregar. (p. 26-27)
- **"Desafiar las nubes"** (Richmond 1993): cuestionar cada fuente y sumidero; preguntarse si pueden agotarse o llenarse y qué feedbacks se excluyen al cortar la cadena. (p. 32)
- **Co-flujo**: estructura paralela que sigue atributos (masa, composición, diseño) de los ítems que recorren la cadena principal (se desarrolla en cap. 12). (p. 36; fig. 6-19)

## Estructuras, diagramas y fórmulas
- **Ecuación fundamental del stock** (ec. 6-1): Stock(t) = Stock(t0) + ∫ desde t0 hasta t de [Entrada(s) − Salida(s)] ds. (p. 4)
- **Forma diferencial** (ec. 6-2): d(Stock)/dt = Entrada(t) − Salida(t) = cambio neto. En general los flujos son funciones del stock, otros estados y parámetros. (p. 4)
- **Notación INTEGRAL** (ec. 6-3): Stock = INTEGRAL(Entrada − Salida, Stock_t0). En Vensim: `Stock = INTEG(Entrada - Salida, Stock inicial)`; el valor inicial es obligatorio y no se infiere de los flujos. (p. 5)
- **Sistema general** (fig. 6-6): dS/dt = f(S, U, C), con S vector de estados, U exógenas, C constantes; cada derivada es en general función no lineal de estados, exógenas y constantes (p. ej., dS4/dt = f4(S3, S4, U3, C3)). Las exógenas se dibujan dentro de un rectángulo de esquinas redondeadas (fuera del límite). (p. 14)
- **Lazo realimentado mínimo** (fig. 6-5): Estado = INTEGRAL(Cambio neto, Estado_t0); Cambio neto = f(Estado). Izquierda: versión causal sin stock explícito; derecha: stock y flujo explícitos. (p. 13)
- **Modelo de población con auxiliares** (fig. 6-7, versión correcta): Población = INTEGRAL(Tasa neta de nacimientos, Pob0); Tasa neta = Población × Tasa fraccional de natalidad; Tasa fraccional = f(Alimento per cápita); Alimento per cápita = Alimento / Población. Dos lazos: R (más gente → más nacimientos → más gente) y B (más gente → menos alimento por persona → menor tasa fraccional → menos nacimientos). Versión reducida incorrecta: Tasa neta = Población × f(Alimento/Población): la población aparece en numerador y denominador, la polaridad del enlace población→nacimientos es ambigua y los dos lazos no se distinguen. En Vensim la f() sería una tabla (lookup) `Tasa fraccional = Tabla efecto alimento(Alimento per capita)`. (p. 13, 15)
- **Servicio al cliente** (fig. 6-8): Clientes esperando = INTEG(Tasa de llegada − Tasa de salida, ...); Tasa de salida = Personal de servicio × Productividad (clientes/hora/persona) × Jornada laboral (horas). Lazos B: cola larga → más horas extra → mayor tasa de salida → menos cola; cola larga → contratar más personal → mayor tasa de salida. Error común: dibujar flechas de Jornada y Personal directamente al stock con signo "−". Correcto: entran al flujo de salida con signo "+"; la reducción del stock la da el hecho de que es una salida. Todos los enlaces de información del lazo son positivos; el signo negativo del lazo lo aporta la salida. (p. 14-16)
- **Cadena de manufactura** (fig. 6-10): WIP = INTEG(Inicio de producción − Terminación, ...); Inventario terminado = INTEG(Terminación − Envíos, ...). El diagrama causal equivalente es técnicamente correcto pero oculta la conservación y hace confusas las polaridades: un aumento de la terminación hace que el inventario sea mayor de lo que habría sido, no que suba; para saber si un stock sube hay que conocer todos sus flujos. (p. 20-21)
- **Desagregación serial** (fig. 6-11): Partes en proceso → (Inicio de ensamble) → Ensambles en proceso → (Inicio de prueba) → Producto en prueba → (Terminación) → Inventario terminado. Para mantener unidades consistentes en la transformación se mide en "equivalentes de widget". (p. 23-24)
- **Desagregación paralela** (fig. 6-12): cadenas de Motores (en proceso → completos), Chasis (en proceso → completos) y Autos en ensamble. Tasa de uso de motores = Tasa de inicio de ensamble × 1 motor/auto (ídem chasis). Inicio de ensamble máximo limitado por la disponibilidad de ambos componentes: en Vensim, `Inicio ensamble = MIN(Inicio deseado, Motores completos/Tiempo min, Chasis completos/Tiempo min)`, lo que crea dos lazos B que acoplan las cadenas. (p. 25-26)
- **Fase de proyecto genérica** (fig. 6-14, Homer et al. 1993): Tareas base esperando habilitación → (habilitación de tareas base) → Tareas esperando ejecución → (ejecución) → Tareas aparentemente completadas, que se dividen en Tareas completadas y Retrabajo no descubierto; la detección de retrabajo devuelve tareas al stock "esperando ejecución". Las dependencias intra e inter fase se modelan con una "compuerta interna" que limita el trabajo disponible según lo completado. (p. 29-30)
- **Automotriz y límites** (figs. 6-16 a 6-18): de una cadena WIP→Inventario con nube de partes y nube de envíos, a una con sectores proveedor (WIP e inventario propio), fabricante (inventario de partes explícito) y concesionarios (stock de concesionario; los concesionarios mantienen 40-60 días de inventario), y luego "autos en circulación" con tasa de desguace, que retroalimenta las ventas. Los rectángulos redondeados marcan límites entre organizaciones/decisores. (p. 32-35)
- **Reciclaje de autos** (fig. 6-19, Zamudio-Ramírez 1996): autos en circulación → desguace legal (a desarmaderos) o abandono ilegal; abandonados salen por recolección a trituradoras o por desarme; desarmaderos → partes usadas (stock) → uso de partes (sumidero); cascos → trituradoras → materiales reciclados (stock) → ventas a procesadores; residuo (fluff) → relleno sanitario. Co-flujos para masa, composición y diseño para desarme. (p. 35-37)

## Reglas prácticas y errores comunes
- Distinguir siempre stock de flujo; la confusión genera subestimación de demoras y miopía. (p. 2)
- Verificar unidades: flujo = unidades del stock / unidad de tiempo; mantener una sola unidad de tiempo en todo el modelo. (p. 8-10; fig. 6-3)
- Usar el test de la instantánea para encontrar stocks, también los mentales (percepciones, expectativas). (p. 9)
- Separar la red física conservada (tuberías) de los enlaces de información (flechas), que no se conservan. (p. 11)
- Nada entra causalmente a un stock salvo sus flujos: nunca dibujar una flecha de información directo a un stock. (p. 14-16)
- Usar auxiliares; una idea por ecuación; no escribir ecuaciones largas que mezclen conceptos (difíciles de leer, entender y modificar si el cliente objeta una parte). (p. 13)
- Elegir dt pequeño y verificar que los resultados no cambian al reducirlo a la mitad. (p. 16, nota 1)
- No suponer exógena una tasa que en la realidad responde al estado del sistema (llegadas a una cola que dependen de su largo): omitir ese feedback "por conveniencia" puede ser un error fatal. (p. 18)
- Mostrar la estructura de stocks y flujos en un diagrama causal cuando representa procesos físicos, demoras o stocks cuyo comportamiento importa para la dinámica. (p. 20)
- Agregar serialmente stocks cuyo tiempo de residencia es corto respecto de la escala temporal de la dinámica de interés (pueden omitirse o fusionarse con los adyacentes). (p. 26-27)
- Agregar en paralelo actividades si (a) se rigen por reglas de decisión similares, (b) usan recursos similares y (c) sus tiempos de residencia son parecidos. Si no (p. ej., planta nueva vs. equipos en planta existente), desagregar. (p. 27, 39-40)
- Empezar con un mapa agregado y agregar detalle solo si el propósito lo requiere; los mapas detallados paralizan, demandan datos y se vuelven obsoletos rápido; el agregado es estable. (p. 26)
- Los clientes piden más detalle del necesario y los modeladores también lo sobreestiman; Roberts estimó que el cliente pide el doble de lo que el modelador cree necesario. Dar el detalle suficiente para que el cliente confíe, sin caer en una "caja negra" cara e inútil; luego podar a medida que gana confianza. (p. 27)
- Diagramas detallados auxiliares (no incluidos en el modelo) sirven para descubrir errores, estimar parámetros y justificar la agregación. (p. 31)
- "Desafiar las nubes": preguntar si la fuente puede agotarse o el sumidero llenarse (desagüe tapado) y qué feedbacks quedan fuera. (p. 32-33)
- Elegir la representación según la audiencia: bañeras, tanques e íconos para clientes no técnicos; nunca humillar con ecuaciones; nunca ocultar el modelo a un cliente curioso; pero el modelador sí debe dominar la matemática de la acumulación. (p. 19-20)
- Los flujos reportados son promedios sobre intervalos; modelar explícitamente demoras de medición/reporte cuando son largas respecto de la velocidad de cambio. (p. 17)

## Ejemplos y casos del texto
- Inventario, empleados, cuenta bancaria: stocks cotidianos con sus flujos. (p. 2)
- Pintura con plomo, cloro de CFC en la estratósfera, creencia sobre una aerolínea: inercia y memoria de los stocks. (p. 5)
- Cartas en tránsito / 1000 invitaciones de boda: toda demora contiene un stock. (p. 6)
- Percepción de envíos en la sede de Taiwán: demora de percepción como stock. (p. 6)
- Granos y José en Egipto: buffers que desacoplan producción y consumo. (p. 7)
- HIV/SIDA 1998: prevalencia 33,4 M (stock), incidencia 5,8 M/año (flujo). (p. 8)
- Río y embalse: medir el flujo en la línea donde entra el agua. (p. 8)
- Figura 6-3: población, empleados, deuda, precio, pedidos esperados con unidades. (p. 10)
- Cuentas a cobrar: información conservada. (p. 11-12)
- Videojuego y población 4-20 años: constante vs. exógena. (p. 12)
- Cola de servicio al cliente: error de flechas al stock. (p. 14-16)
- Velocímetro, PBI trimestral: flujos medidos como promedios. (p. 17)
- Fila de supermercado y buques petroleros: cuándo discreto vs. continuo. (p. 18)
- Simulador de reclamos de seguros con íconos de cartas y personas (Kim 1989): comunicar stocks intangibles. (p. 19-20; fig. 6-9)
- Escasez de nafta de 1979 (desafío): los conductores llenando el tanque trasladan el stock de las estaciones a los autos. (p. 22-23)
- Energía de EE.UU.: reservas sí, inventarios de crudo no en modelos de largo plazo; al revés en modelos de precio spot. (p. 27)
- Planta de celulosa (Homer et al. 1993): agregación en fases genéricas, recipientes de reactor desagregados por estar en el camino crítico; reducción de ≥30% del plazo. (p. 28-31)
- Industria automotriz: ampliación sucesiva del límite. (p. 32-35)
- Reciclaje de autos: el diseño para desarme no tiene efecto por años, y luego genera exceso de partes usadas que baja precios y anula el beneficio; autos más livianos pueden aumentar abandono y residuos. (p. 35-39)

## Aplicación a DiagnoSim
- **Stocks típicos (test de la instantánea en la clínica)**: Turnos agendados pendientes (pacientes), Pacientes en sala de espera, Pacientes en admisión, Pacientes en estudio (en equipo RX/TC/RM/eco), Estudios realizados sin informar (backlog de informes), Informes en revisión/firma, Informes listos sin entregar, Técnicos, Médicos informantes, Equipos operativos, Equipos en mantenimiento, Reprogramaciones pendientes. Intangibles: Demora percibida por los pacientes, Reputación/satisfacción, Fatiga del personal, Tiempo de espera esperado por la gestión.
- **Flujos y unidades**: si los stocks están en "pacientes" o "estudios", los flujos van en pacientes/día o estudios/hora; elegir una unidad de tiempo única (p. ej., día o hora) y aplicarla a todo el modelo. Tasa de llegadas, tasa de admisión, tasa de inicio de estudio, tasa de finalización de estudio, tasa de informe, tasa de entrega, tasa de ausentismo (no-show), tasa de reprogramación, contratación/rotación de técnicos.
- **Ecuaciones Vensim**: `Estudios sin informar = INTEG(Tasa de estudios realizados - Tasa de informes, inicial)`; `Tasa de informes = MIN(Estudios sin informar/Tiempo minimo de informe, Medicos informantes * Productividad informes * Horas por dia)`; esta última respeta la regla de la cola (fig. 6-8): médicos y horas entran al flujo de salida con "+", no al stock.
- **Conservación**: cada paciente/estudio que entra debe salir por un flujo explícito (atendido, ausente, reprogramado, derivado, cancelado); controlar que la suma de stocks + acumulados de salidas = acumulado de entradas (test de balance de masa).
- **Información vs. material**: la cantidad de turnos libres visible en el sistema de agenda es información (no se consume al consultarla); los turnos ocupados sí son un stock conservado.
- **Agregación serial**: admisión y espera pueden fusionarse si su tiempo de residencia (minutos) es corto respecto del horizonte (semanas/meses para analizar backlog de informes); en un modelo de operación diaria deben estar separadas.
- **Agregación paralela**: RX y eco (alta rotación, sin turno largo) pueden agregarse si tienen reglas de agenda y tiempos similares; TC y RM conviene desagregarlas (tiempos de estudio, preparación, contraste, costo y cuello de botella distintos), o usar subíndices (subscripts) por modalidad en Vensim.
- **Desafiar las nubes**: la "fuente" de pacientes no es infinita (demanda derivada por médicos/obras sociales que reacciona a la demora: lazo de balking/abandono); el "sumidero" de informes entregados podría alimentar repeticiones de estudios o reclamos; los técnicos contratados vienen de un mercado laboral finito.
- **Feedback de llegadas**: no modelar la demanda como exógena si la demora de turnos hace que pacientes vayan a otra clínica (lazo B de pérdida de demanda).
- **Medición**: los indicadores de "estudios por día" son promedios con demora de reporte; la gestión reacciona a una percepción (stock suavizado con SMOOTH) y no al valor instantáneo.
- **Continuo vs. discreto**: para políticas de capacidad y backlog, aproximar pacientes como flujo continuo es aceptable; para optimizar la agenda minuto a minuto, el enfoque sería simulación discreta.
- **Retrabajo**: estudios repetidos por mala calidad de imagen o informes rectificados se modelan como en la fig. 6-14 (retrabajo no descubierto que vuelve al stock pendiente).

## Ver también
- sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows
- sterman-business-dynamics-cap08-closing-the-loop
- sterman-business-dynamics-cap05-guidelines-causal-loop-diagrams
- sterman-business-dynamics-cap04-structure-and-behavior
- warren-cap03-resource-accumulation
- meadows-2009-thinking-in-systems-cap01-02
- morecroft-strategic-modelling-cap03
