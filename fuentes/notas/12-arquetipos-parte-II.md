---
fuente: 12-arquetipos-parte-II
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa)
capitulo: Módulo 12 — Estructuras dinámicas recurrentes: arquetipos, parte II
paginas_pdf: 9
---
# Arquetipos sistémicos (parte II)

## Resumen
Completa la serie de ocho arquetipos con: Límites al éxito, Corrimiento de la carga/adicción, Éxito al exitoso y Tragedia de los bienes comunes. Para cada uno da la estructura de lazos, ejemplos y la palanca de solución. La regla común es que el primer paso para resolverlos es reconocer el arquetipo.

## Conceptos clave
- **Límites al éxito (Limits to Success/Growth)**: un lazo R1 de crecimiento (esfuerzo, resultados, más esfuerzo) choca con un lazo B2 que activa una acción limitante por un límite natural o impuesto. Los actores atribuyen el crecimiento a su propio esfuerzo; cuando el rendimiento cae, empujan más fuerte y encuentran más resistencia ("pared"). (p. 1–2)
- **Palanca de Límites al éxito**: identificar el factor limitante y superarlo o removerlo, no empujar el lazo R; si no, el límite vuelve, opere quien opere el sistema. (p. 2)
- **Corrimiento (desplazamiento) de la carga / adicción (Shifting the Burden)**: para un síntoma hay dos caminos. La solución interna o fundamental (B2) es lenta y tiene demora; la intervención externa o sintomática (B1) es rápida. La intervención externa genera dependencia, que debilita la solución interna (R3: intervención externa → dependencia → menos solución interna → más síntoma → más intervención externa). (p. 2–3)
- **Palanca de Corrimiento de la carga**: priorizar las soluciones internas aceptando demoras y costos iniciales, y evitar que se forme el R3. (p. 4)
- **Éxito al exitoso (Success to the Successful)**: dos lazos R (R1 y R2) que actúan sobre la "preferencia en la asignación de recursos hacia A en lugar de B". Quien recibe primero gana desempeño y con eso justifica recibir más; el otro queda relegado. La asignación inicial determina el destino. (p. 4–5)
- **Palanca de Éxito al exitoso**: distribución equitativa de recursos o, al menos, decidir conociendo los efectos de largo plazo de una asignación inicial desigual. Advertencia: igualar puede perjudicar a quien realmente merece prioridad. (p. 5–6)
- **Tragedia de los bienes comunes (Tragedy of the Commons)**: dos o más operadores (A y B) maximizan ganancias sobre un recurso común. R1 y R2 (más actividad, más ganancia, más actividad); B5 y B6 (la actividad total agota el recurso y baja el rendimiento individual); R3 y R4 (ante la caída de rendimiento, cada uno aumenta su actividad para cumplir su meta). El resultado es el agotamiento del recurso. (p. 6–7)
- **Palanca de la Tragedia**: acuerdos de uso sustentable, vedas u otros mecanismos de gobierno del recurso (Ostrom, 1990; Basurto y Ostrom, 2009; Verrax, 2019). (p. 7)

## Estructuras, diagramas y fórmulas
- **Fig. 1, Límites al éxito**: R1: Esfuerzos →+ Resultados/desempeño →+ Esfuerzos. B2: Resultados →+ Acción limitante →− Resultados, donde la acción limitante depende de un límite o condición restrictiva. Ejemplo: Ventas por boca a boca → Producción → Presión y desgaste de máquinas → menos Producción → menos Ventas. En Vensim, `Resultados` limitado con `MIN(demanda, capacidad)` o con un lookup de efecto en función de la relación uso/límite. (p. 1–2)
- **Fig. 2, Corrimiento de la carga**: B1: Síntoma →+ Intervención externa →− Síntoma. B2: Síntoma →+ Solución interna →(−, con demora ||) Síntoma. R3: Intervención externa →+ Dependencia →− Solución interna →(−) Síntoma →+ Intervención externa. En Vensim, la dependencia es un stock que acumula el uso de la intervención externa (`INTEG(uso_externo - olvido)`) y reduce la capacidad interna (otro stock que se erosiona). (p. 2–3)
- **Fig. 3, Éxito al exitoso**: Preferencia en la asignación hacia A →+ Recursos para A →+ Éxito de A →+ Preferencia (R1); Preferencia →− Recursos para B →+ Éxito de B →− Preferencia (R2, con dos negativas). En Vensim, la fracción asignada a A es `f(Exito_A/(Exito_A+Exito_B))` y el éxito es un stock alimentado por los recursos. (p. 4–5)
- **Fig. 4, Tragedia de los bienes comunes**: para cada operador i, R: Actividad_i →+ Ganancia_i →+ Actividad_i. Actividad total = A + B →− Recurso común (o rendimiento por actividad) →+ Ganancia_i (B5, B6). Brecha Meta de ganancia − Ganancia →+ Actividad_i (R3, R4). En Vensim, `Recurso = INTEG(regeneracion - extraccion_total, R0)`, con `rendimiento = LOOKUP(Recurso/R_max)`. (p. 6–7)

## Reglas prácticas y errores comunes
- Reconocer el arquetipo es el primer paso para resolverlo. (p. 2)
- En Límites al éxito, no redoblar el esfuerzo cuando el rendimiento cae: buscar la restricción. (p. 2)
- En Corrimiento de la carga, desconfiar de la solución que "funciona" pero posterga el desarrollo de la capacidad propia (tercerización, importación de tecnología). (p. 3–4)
- En Éxito al exitoso, revisar los criterios de asignación iniciales y sus efectos acumulativos. (p. 5–6)
- En la Tragedia, la racionalidad individual lleva al desastre colectivo; hacen falta reglas de coordinación. (p. 7)
- Lectura: Meadows (2008) cap. 5, pp. 111–141; Meadows (1996) sobre los váuchers educativos como "éxito al exitoso". (p. 6–7)

## Ejemplos y casos del texto
- Ventas por boca a boca que desgastan las máquinas: Límites al éxito. (p. 1–2)
- Adicción a una sustancia: Corrimiento de la carga. (p. 3)
- Tercerización en lugar de capacitación interna: Corrimiento de la carga. (p. 3)
- País que importa tecnología en vez de desarrollarla, con pérdida de soberanía: Corrimiento de la carga. (p. 3–4)
- Barrios con y sin infraestructura (tierra, impuestos, más obras): Éxito al exitoso. (p. 5)
- Hermano más apoyado por sus padres: Éxito al exitoso. (p. 5)
- Productos con o sin apoyo publicitario: Éxito al exitoso. (p. 5)
- Váuchers educativos en EE. UU. (Meadows, 1996): Éxito al exitoso. (p. 6)
- Cuenca pesquera: Tragedia de los bienes comunes. (p. 7)

## Aplicación a DiagnoSim
- **Límites al éxito**: el crecimiento de derivaciones por reputación choca con la capacidad del resonador o del tomógrafo, con la cantidad de informantes o con el espacio de sala de espera. La clínica responde con más marketing (empujar el R) en lugar de remover el límite (más horas o turnos de equipo, otro equipo, telerradiología).
- **Corrimiento de la carga**: tercerizar los informes por telerradiología, o cubrir con técnicos contratados por agencia, alivia rápido el backlog pero posterga la formación de informantes y técnicos propios. Se crea dependencia (stock "Capacidad interna" que se erosiona y aumenta el costo). Otra variante es tapar el ausentismo de pacientes con sobreturnos en lugar de usar recordatorios y confirmación de turnos (solución fundamental).
- **Éxito al exitoso**: asignar horarios de equipo y personal entre modalidades o sedes. La modalidad más rentable (por ejemplo, RM) recibe más franjas, crece y justifica más, mientras eco o RX quedan relegadas con esperas largas. Lo mismo entre convenios: la prepaga que más paga obtiene turnos antes.
- **Tragedia de los bienes comunes**: varios servicios o médicos derivantes comparten un recurso común (el resonador, el pool de técnicos, las horas de anestesista para estudios con sedación). Cada uno maximiza sus turnos y el recurso se satura o se desgasta (mantenimiento postergado). Se resuelve con cupos por servicio, reglas de agenda y ventanas protegidas de mantenimiento (veda).
- Test del agente: mapear las políticas propuestas contra los ocho arquetipos (11 + 12) y señalar cuál se activa.

## Ver también
11-estructuras-dinamicas-recurrentes, 10-dinamica-burbujas-expansion-colapso, 01-introduccion-sistemas-complejos, 09-estructuras-dinamicas-fundamentales
