---
fuente: 10-dinamica-burbujas-expansion-colapso
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa, y adaptadas de Sterman, *Business Dynamics*, pp. 123 y 351)
capitulo: Módulo 10 — Dinámica de las burbujas: expansión y colapso
paginas_pdf: 10
---
# Dinámica de burbujas: expansión y colapso; sistemas estables e inestables

## Resumen
Describe el modo de expansión y colapso (boom and bust): un crecimiento exponencial que se desploma de golpe. Su estructura es la de la curva S, pero con una capacidad de carga que no es constante sino que se erosiona a medida que crece el estado (se consume un stock). Los ejemplos son las consolas de videojuegos (Atari frente a la obsolescencia programada de Sony), las calculadoras, las heladeras en un mercado virgen, las burbujas y los esquemas Ponzi. La segunda parte define los sistemas estables (vuelven al equilibrio tras una perturbación: oferta y precio de commodities) e inestables (se alejan: corrida bancaria), y señala que en los inestables el sentido depende del primer impulso.

## Conceptos clave
- **Expansión y colapso (boom and bust)**: crecimiento acelerado hasta un límite y caída abrupta posterior. (p. 1)
- **Diferencia con la S**: en la S la capacidad de carga es constante; en el colapso, la capacidad se reduce a medida que crece el estado, de modo que el crecimiento se frena antes y cambia de signo. (p. 1, 3)
- **Agotamiento de un stock**: el colapso ocurre porque se agota el stock que alimentaba el crecimiento (clientes potenciales, dinero en la corrida). (p. 1)
- **Nivel posterior al colapso**: puede ser casi nulo o un nivel de reposición (vida útil del producto más crecimiento orgánico del mercado). (p. 1–2)
- **Boca a boca / imitación**: el lazo R que acelera la adopción. (p. 2, 4)
- **Obsolescencia programada**: estrategia para reiniciar el ciclo, como Sony con una PlayStation nueva cada 6–7 años. (p. 2)
- **Riesgo de sobreexpansión**: entusiasmarse con el crecimiento exponencial y ampliar capacidad acelera el agotamiento del mercado y agrava la caída. Hay que monitorear el stock de quienes todavía no compraron. (p. 5)
- **Burbujas y Ponzi**: funcionan hasta que se agota el ingreso de gente nueva. (p. 5)
- **Sistema estable**: después de sacarlo del equilibrio, tiende a volver a él. No significa que esté inmóvil. (p. 5–6)
- **Sistema inestable**: después de una perturbación se aleja y no vuelve sin un factor externo (por ejemplo, el Banco Central inyectando liquidez o garantizando depósitos). (p. 6, 8)
- **Profecía autocumplida**: en la corrida, la veracidad del rumor inicial no importa; los retiros lo vuelven verdad. (p. 7)
- **Bidireccionalidad del sistema inestable**: el mismo lazo R puede producir un círculo vicioso o uno virtuoso según el signo del primer impulso. (p. 8)
- **Analogía de la bola (Sterman p. 351)**: en el fondo de un valle, la fuerza correctora se opone a la discrepancia (estable); en la cima de una colina, la fuerza va en el mismo sentido que la discrepancia (inestable). (p. 8)

## Estructuras, diagramas y fórmulas
- **Fig. 1**: ventas de Atari, NES, Megadrive y PlayStation 1–3, todas con expansión y colapso (Marchand y Hennig-Thurau, 2013; ver figura 1 en p. 2). Atari pasó de unos 30 millones de dólares anuales a cerca de 2.000 millones en 1983 y cayó casi a cero en 1984 (Paich y Sterman, 1993). (p. 1–2)
- **Fig. 2 (adaptada de Sterman p. 123)**: estructura S (R: Estado → Tasa neta → Estado; B: Estado/Capacidad → Fracción neta) más una relación Estado →− Capacidad de carga (erosión). En Vensim: `Capacidad = INTEG(-erosion, C0)`, con `erosion = f(Estado)`. (p. 3)
- **Fig. 3 (heladeras)**: stock de Hogares sin heladera (potenciales) que alimenta el flujo de Ventas hacia Hogares con heladera. Lazo R: Hogares con heladera →+ Imitación y boca a boca →+ Ventas →+ Hogares con heladera. Lazo B: Ventas →− Hogares sin heladera →+ Ventas (agotamiento). Supuestos: sin reposición (la vida útil supera la del comprador) y sin crecimiento de población. Es la estructura del modelo de difusión tipo Bass. Formulación: `Potenciales = INTEG(-ventas, P0)`; `Adoptantes = INTEG(ventas, A0)`; `ventas = Potenciales*(p + q*Adoptantes/Poblacion_total)`, con p de publicidad y q de imitación. Si se agrega capacidad instalada, las ventas quedan como `MIN(ventas_potenciales, capacidad)`. (p. 4–5)
- **Fig. 4 (sistema estable, commodities)**: dos lazos B que pasan por Precio. Precio →− Cantidad demandada → Brecha oferta-demanda → Presión para bajar precios →− Precio (bucle externo con 3 negativas); Precio →+ Cantidad ofertada →+ Brecha →+ Presión →− Precio (bucle interno con 1 negativa). En ambos la cantidad de negativas es impar, así que son B. (p. 5–6)
- **Fig. 5 (corrida bancaria, inestable)**: Percepción de iliquidez →+ Sensación de fragilidad →+ Retiros de dinero →− Disponibilidad real de dinero →− Percepción de iliquidez. Tiene dos negativas, así que es R. (p. 7)
- **Fig. 6**: estructuras simples estable (fuerza = −k·discrepancia) e inestable (fuerza = +k·discrepancia) con la analogía de la bola (ver figura 6 en p. 8).

## Reglas prácticas y errores comunes
- En procesos de adopción, monitorear permanentemente el stock de potenciales, no solo las ventas. (p. 5)
- No escalar la capacidad extrapolando un crecimiento exponencial. (p. 5)
- Prever la demanda de reposición y las estrategias de renovación (nuevos modelos, nuevos mercados) para evitar el colapso a cero. (p. 2, 4)
- Ante un sistema inestable, la intervención externa debe ser rápida y creíble (inyección de liquidez, garantía). (p. 8)
- Lecturas: Sterman (2000) cap. 4, pp. 123–127, y cap. 10, pp. 349–364. (p. 9)

## Ejemplos y casos del texto
- Corrida bancaria: R limitado por el dinero disponible; sistema inestable. (p. 1, 6–8)
- Lanzamiento de un producto: saturación seguida de reposición. (p. 1)
- Atari en los 80 y PlayStation: colapso frente a obsolescencia programada. (p. 1–2)
- Calculadoras portátiles: la demanda insatisfecha se cubre y el mercado queda en reposición. (p. 2–3)
- Heladeras en un mercado virgen: difusión con agotamiento. (p. 3–5)
- Burbujas y esquemas Ponzi. (p. 5)
- Oferta y precio de commodities: sistema estable. (p. 5–6)
- La bola en el valle o en la colina. (p. 8)

## Aplicación a DiagnoSim
- **Boom and bust de un nuevo servicio**: lanzar un chequeo preventivo (por ejemplo, un screening por RM o un convenio corporativo) consume un stock finito de pacientes elegibles que no se lo hicieron. `Elegibles = INTEG(-adopciones + nuevos_elegibles, E0)`. Si la clínica compra un equipo extrapolando el pico, después queda con capacidad ociosa. Hay que modelar la reposición (frecuencia de control recomendada, por ejemplo anual) como flujo de vuelta de "Realizados" a "Elegibles".
- **Capacidad que se erosiona**: sobreutilizar los equipos sin mantenimiento hace que la propia actividad reduzca la capacidad disponible (más uso, más fallas, menos equipos operativos). Es la estructura de colapso de la Fig. 2.
- **Sistema inestable de reputación**: rumores o reseñas negativas → menos derivaciones → menos ingresos → menos inversión o personal → peor servicio → más reseñas negativas (R). También funciona como círculo virtuoso. Ante un shock, actuar rápido (comunicación, refuerzo temporal).
- **Sistema estable**: ajuste de la agenda. Si la demanda sube, crece la demora de turno, algunos pacientes eligen otra clínica y la demora baja. Tiene dos lazos B, como el de commodities.
- Test: perturbar el modelo con `PULSE` o `STEP` y ver si regresa (estable) o diverge (inestable).

## Ver también
09-estructuras-dinamicas-fundamentales, 11-estructuras-dinamicas-recurrentes, 12-arquetipos-parte-II, 07-lazos-cerrados
