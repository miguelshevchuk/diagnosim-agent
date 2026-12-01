---
fuente: 02-pensamiento-sistemico
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra
capitulo: Módulo 2 — Pensamiento sistémico
paginas_pdf: 6
---
# Pensamiento sistémico

## Resumen
Contrapone el pensamiento analítico-reduccionista (Descartes, Taylor) con el pensamiento sistémico. La tesis es que los sistemas sociales no son "contraintuitivos": lo que falla es nuestro modelo mental, que deja afuera variables y fuerzas. Como las causas suelen estar lejos en el espacio y en el tiempo y se acumulan hasta superar umbrales, hace falta considerar el todo, las partes y los vínculos entre ellas. Incluye la definición de Arnold y Wade (2015).

## Conceptos clave
- **Comportamiento contraintuitivo (Forrester)**: el resultado inesperado ("hago a, espero b, pasa c") revela una comprensión deficiente, no una realidad caprichosa. (p. 1)
- **Imagen mental vs. realidad**: actuamos según apariencias, experiencia, valores y creencias, y solo vemos lo que queremos o podemos ver. (p. 1)
- **Efectos "colaterales" o "secundarios"**: etiqueta que da tranquilidad y diluye responsabilidades; en el sistema son simplemente efectos. (p. 1)
- **Pensamiento analítico / reduccionismo**: dividir el objeto en partes mínimas y reconstruir; supone que el todo es la suma de las partes. Es la base del método científico y del management científico de Taylor (la empresa como mecanismo). (p. 2)
- **Sobreespecialización**: consecuencia del reduccionismo; cada gerente atiende lo suyo sin mirar el impacto en los demás. (p. 2)
- **Límites del método científico**: sirve para la mecánica de un órgano, pero no explica muchedumbres ni la evolución de la productividad en el tiempo. (p. 2)
- **Causas distantes y acumulación**: los problemas se gestan lentamente, ocultos, y se disparan al cruzar un umbral (por ejemplo, el clima laboral). (p. 3)
- **Sistemas adaptativos**: los sistemas sociales aprenden y acumulan experiencia, así que el mismo estímulo no da siempre la misma respuesta. Predecirlos o controlarlos solo con herramientas analíticas es en vano. (p. 3)
- **Pensar sistémicamente**: considerar el todo, cada parte y los vínculos entre ellas. No es "mirar el bosque en vez del árbol", sino el árbol, el bosque y las relaciones. (p. 3–4)
- **Definición de Arnold y Wade (2015)**: conjunto de habilidades analíticas sinérgicas para identificar y comprender sistemas, predecir su comportamiento y diseñar modificaciones que logren los efectos buscados. Esas habilidades forman, a su vez, un sistema. (p. 4)

## Estructuras, diagramas y fórmulas
- Sin diagramas ni ecuaciones. Una idea implícita útil para modelar: **acumulación más umbral**. Las decisiones se suman en un stock (el clima laboral) y el comportamiento cambia de golpe al pasar cierto nivel. En Vensim: un stock INTEG y una relación no lineal (tabla/lookup) que dispara el efecto. (p. 3)
- Analogía de la inundación: la causa (lluvias semanas antes, aguas arriba) está separada del efecto por una **demora** y por la distancia. (p. 3)

## Reglas prácticas y errores comunes
- Ante un resultado "contraintuitivo", revisar el modelo mental: qué variables o fuerzas quedaron afuera. (p. 1)
- No conformarse con suprimir síntomas; la tarea es encontrar causas. (p. 3)
- No esperar linealidad ni repetibilidad en sistemas sociales. (p. 3)

## Ejemplos y casos del texto
- Campaña de marketing con promociones que termina con menos clientes que al inicio: ilustra variables ignoradas, no un sistema caprichoso. (p. 1)
- Inundación por lluvias lejanas: causa distante en el espacio y en el tiempo. (p. 3)
- Caída abrupta del clima laboral: acumulación de decisiones hasta un umbral. (p. 3)
- Corazón y paloma frente a una muchedumbre: alcance y límites del reduccionismo. (p. 2)
- Recursos complementarios: videos de Ackoff (mecanicista vs. sistémico) y de Senge, y la lectura de Forrester (2000). (p. 1, 4)

## Aplicación a DiagnoSim
- Si se baja el precio o se hace una campaña para captar pacientes, la demanda puede subir, alargar la demora para conseguir turno y la espera, y terminar en pérdida de pacientes (incluidos los fieles). Ese "contraintuitivo" sale de no haber modelado la capacidad.
- Clima laboral de técnicos o burnout como stock que acumula presión (horas extra, sobreturnos) y se dispara pasado un umbral: más ausentismo y rotación. Conviene modelarlo con un lookup no lineal.
- Evitar el modelo por áreas: admisión, sala de equipos e informes deben estar vinculados en el mismo modelo.
- Los pacientes y las derivaciones de médicos se adaptan (por ejemplo, ante la demora derivan a otra clínica), así que las respuestas no son constantes y conviene modelar la retroalimentación de la reputación.

## Ver también
01-introduccion-sistemas-complejos, 03-razonamiento-lazo-cerrado-y-abierto, 04-sistemas-y-modelos-mentales
