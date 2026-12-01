---
fuente: 06-retroalimentacion
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa)
capitulo: Módulo 6 — Retroalimentación
paginas_pdf: 7
---
# Retroalimentación (feedback)

## Resumen
Define la retroalimentación como el regreso de la información sobre el resultado de una acción al punto donde se decide. Distingue la retroalimentación positiva (refuerza, desestabiliza y genera crecimiento exponencial) de la negativa (corrige, busca una meta y estabiliza). La polaridad de un lazo se obtiene con la regla de los signos. Introduce dos tipos de demora, material y de información, y su efecto típico: las oscilaciones. Ejemplos: el conflicto fabril, el aire acondicionado y la explotación de recursos y las adicciones.

## Conceptos clave
- **Retroalimentación / feedback**: proceso por el cual la información sobre el resultado de una acción vuelve como dato de entrada al decisor, que corrige su acción (tiro de prueba en el tiro al blanco). (p. 1)
- **Circularidad**: la acción se propaga en cascada y, desde alguna variable, la información regresa al origen. (p. 1)
- **Feedback positivo / negativo**: el positivo refuerza la acción inicial; el negativo la contrarresta. Los signos no implican juicio de valor ni moral. (p. 1)
- **Polaridad de un lazo**: se determina con la regla de los signos sobre todas las relaciones del circuito. Con una cantidad impar de relaciones negativas, el lazo es negativo (balanceador); con cero o una cantidad par, es positivo (reforzador). (p. 2)
- **No todo lazo causal es feedback**: para serlo, la cadena tiene que volver a la variable de partida, directamente o a través de varios eslabones. (p. 2)
- **Lazo positivo = inestable**: tiende a desestabilizar y escalar (comportamiento exponencial, insostenible a largo plazo). (p. 2, 4)
- **Lazo negativo = estabilizador**: mantiene el equilibrio. Todo dispositivo que mide el entorno y corrige contiene al menos uno. (p. 3–4)
- **Demora material**: tiempo para que algo físico ocurra (llegada de un pedido, contratación, efecto de una campaña). (p. 2)
- **Demora de información**: tiempo desde que algo ocurre hasta que lo conocen quienes gestionan. (p. 2)
- **Efecto de las demoras**: distorsionan la dinámica y producen comportamientos inesperados, en particular oscilaciones. (p. 2–3)
- **Historia del control por feedback**: el reloj de agua de Ktesibios (siglo III a. C., válvula flotadora) y el regulador centrífugo de Watt (primera aplicación industrial). Hoy, auriculares con cancelación de ruido, amplificadores, servomecanismos y pilotos automáticos. (p. 3)
- **Homeostasis**: el cuerpo humano como conjunto de lazos negativos (temperatura, apetito por nutrientes, sentidos de alerta). (p. 4)

## Estructuras, diagramas y fórmulas
- **Fig. 1 (conflicto fabril)**: lazo superior Sanciones →+ Malestar familiar →+ Deseo de abandonar la lucha →− Conflicto →+ Sanciones. Tiene una relación negativa, así que es un lazo **negativo / B**. Lazo inferior Sanciones →+ Enojo →+ Conflicto →+ Sanciones. Todas positivas, así que es **positivo / R** (escalada). (p. 1–2)
- **Fig. 2 (aire acondicionado)**: Temperatura deseada y Temperatura real → Brecha (deseada − real) → Accionamiento del compresor y ventiladores → Temperatura real (baja) → Brecha. Es un lazo **B** de búsqueda de meta; al llegar a la meta, el equipo se enciende y apaga para mantenerla. En Vensim, `Temperatura = INTEG(-enfriamiento + ganancia_calor, T0)` y `enfriamiento = MAX(0, (Temperatura - T_deseada)/tiempo_ajuste)`. (p. 3–4)
- **Fig. 3 (recursos naturales)**: Decisión de explotar →+ Recursos extraídos →+ Ganancias →+ Incentivos →+ Decisión de explotar. Es un lazo **R** con crecimiento exponencial que termina por agotamiento del recurso o por regulación (lazos no dibujados). Con la misma estructura se modela la adicción (consumo → euforia → incentivo → decisión de consumir). (p. 4–5)
- Demoras en Vensim: material, `DELAY3(flujo, tiempo)` o un stock intermedio; de información o percepción, `SMOOTH(variable, tiempo de percepción)`. (p. 2; formulación de referencia)

## Reglas prácticas y errores comunes
- "Positivo" y "negativo" describen el sentido de la reacción, no si es bueno o malo. (p. 1)
- Verificar que la cadena realmente cierre sobre la variable de origen antes de llamarla lazo de feedback. (p. 2)
- Buscar las demoras (materiales y de información) cuando aparecen oscilaciones. (p. 2–3)
- Todo lazo R tiene un fin: identificar qué lazos B o qué límites (recurso, regulación) lo frenarán. (p. 5)
- Lecturas: Morecroft (2015) cap. 2, pp. 40–61, y cap. 4, pp. 91–107; Sterman (2000) cap. 11, pp. 411–467 (demoras). (p. 3, 5)

## Ejemplos y casos del texto
- Tiro al blanco con tiros de ensayo: definición de feedback. (p. 1)
- Informes de gestión que ajustan los planes de la empresa: feedback organizacional. (p. 1)
- Conflicto fabril: un lazo B y un lazo R en competencia. (p. 1–2)
- Ktesibios y Watt: historia del control por feedback. (p. 3)
- Aire acondicionado: lazo B de búsqueda de meta. (p. 3–4)
- Cuerpo humano: homeostasis. (p. 4)
- Explotación de recursos naturales y adicción: lazo R con crecimiento exponencial. (p. 4–5)

## Aplicación a DiagnoSim
- **Lazo B de agenda**: Demora para conseguir turno (backlog) → la gerencia abre más franjas o extiende el horario → aumenta la capacidad de estudios/día → baja el backlog. Es un control tipo termostato, con meta = demora objetivo (por ejemplo, 7 días para RM).
- **Lazo R de reputación**: Calidad y puntualidad de informes → Satisfacción de los derivantes → Derivaciones → Ingresos → Inversión en equipos y personal → Calidad. Puede crecer, o colapsar si se invierte el sentido.
- **Lazo R de burnout**: Presión → Ausentismo de técnicos → Menos técnicos presentes → más Presión.
- **Demoras materiales**: contratar o capacitar a un técnico de RM, instalar un equipo, el tiempo de proceso del informe. **Demoras de información**: la gerencia ve la demora de informes recién en el reporte mensual; la reputación se percibe con meses de rezago. Modelarlas con `SMOOTH` y esperar oscilaciones, por ejemplo contratar de más y después congelar vacantes.
- Test del agente: para cada lazo identificado, contar las relaciones negativas para clasificarlo R/B, y verificar que cierre sobre la variable de origen.

## Ver también
05-lazos-causales, 07-lazos-cerrados, 08-mapas-de-lazos-causales, 09-estructuras-dinamicas-fundamentales
