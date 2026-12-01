---
fuente: 01-introduccion-sistemas-complejos
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra
capitulo: Módulo 1 — Introducción a los sistemas complejos
paginas_pdf: 7
---
# Introducción a los sistemas complejos

## Resumen
Módulo introductorio. Sostiene que las herramientas lineales y mecanicistas no alcanzan en un entorno incierto, volátil e interconectado. Repasa los orígenes de la Dinámica de Sistemas (Forrester, *Limits to Growth*/World3) y plantea la idea central: casi nunca hay un problema aislado sino un "sistema de problemas". Por eso es fácil confundir síntomas con causas, y una intervención que alivia en el corto plazo puede empeorar las cosas en el largo. Cierra con la idea de un "desajuste evolutivo": nuestra cognición es cortoplacista y reactiva, y la complejidad que generamos la supera.

## Conceptos clave
- **Pensamiento sistémico aplicado**: corriente relativamente reciente que busca conciliar el método científico con problemas sociales interconectados; se ofrece como herramienta para contextos inciertos y complejos. (p. 1)
- **Dinámica de Sistemas (System Dynamics)**: disciplina que inicia Jay Forrester a mediados de los años 50 (artículo en HBR de 1958; libros *Industrial* 1961, *Urban* 1969 y *World Dynamics* 1971). (p. 1)
- **The Limits to Growth / World3**: modelo mundial del MIT para el Club de Roma (Meadows et al., 1972 y 1974) sobre población e industria en un mundo finito. (p. 1–2)
- **Síntoma vs. causa**: el problema que se ve primero suele ser solo el síntoma de una estructura más profunda. Eliminar el síntoma se lee como un éxito, pero el problema vuelve, a veces agravado. (p. 2, 4)
- **Doble proceso ante un síntoma**: correr en paralelo (1) una corrección inmediata, si hace falta, y (2) una indagación sistémica de las causas reales. (p. 3)
- **Sistema de problemas (Ackoff, 1979)**: los gerentes enfrentan situaciones dinámicas de problemas interconectados que cambian e interactúan entre sí, no problemas independientes. (p. 4)
- **Subóptimo global / silos**: la mejor solución para cada problema por separado puede no ser la mejor para el sistema; es típico de las culturas de silos. (p. 4)
- **Desajuste evolutivo**: el entorno se volvió complejo más rápido de lo que evolucionaron nuestras capacidades cognitivas, hechas para lo inmediato. (p. 5–6)
- **Cortoplacismo y reactividad**: no consideramos espontáneamente causas múltiples, lejanas en el espacio o en el tiempo, ni efectos sobre actores fuera de nuestra vista. (p. 6)

## Estructuras, diagramas y fórmulas
- No trae diagramas ni ecuaciones. Implícitamente aparece un **lazo reforzador destructivo** (ejemplo de la máquina): recorte de técnicos → menos mantenimiento preventivo → más fallas → menos capacidad → más carga sobre las máquinas que siguen andando → más roturas. Se manifiesta con **demora**: mientras la máquina es nueva no se nota. (p. 3)
- Ejemplo de la fiebre: estructura tipo "desplazamiento de la carga". El antipirético (solución sintomática) alivia rápido; el antibiótico (solución fundamental) ataca la causa. Abusar de lo sintomático tiene un efecto colateral (intoxicación). (p. 3)

## Reglas prácticas y errores comunes
- No dar por resuelto un problema porque desapareció el síntoma. (p. 2)
- Ante una falla, rastrear causas "aguas arriba": compras, presupuesto, capacitación, dotación, mantenimiento preventivo. (p. 2–3)
- Desconfiar de optimizar por área (silos). (p. 4)
- Insistir con recetas que ya fallaron, como si la solución dependiera de la cantidad de intentos, es señal de no haber entendido el problema. (p. 6)

## Ejemplos y casos del texto
- Máquina parada por una pieza rota: la causa raíz migra hacia el mantenimiento, la capacitación, los repuestos no originales, los recortes de personal y el espiral de sobreuso. (p. 2–3)
- Fiebre vs. infección: ibuprofeno contra antibiótico; síntoma contra causa. (p. 3)
- Gobiernos, empresas y líderes que atacan síntomas o miran el próximo trimestre ("dar pescado" en lugar de enseñar a pescar, y sobrepesca). (p. 5)

## Aplicación a DiagnoSim
- Que se demoren los informes o se alargue la espera en sala es un *síntoma*. Las causas pueden estar en la agenda de turnos (sobreturnos), el ausentismo, la dotación de técnicos o de médicos informantes, el mantenimiento preventivo de los equipos de TC/RM o los reprocesos de estudios mal adquiridos.
- Análogo directo de la máquina: recortar mantenimiento preventivo del resonador → más paradas no programadas → reprogramaciones → más presión para meter turnos en los equipos que funcionan → más desgaste y más fallas. Es un lazo R con demora. En Vensim: stock "Equipos operativos" con flujo de fallas que depende de un stock "Mantenimiento atrasado".
- "Doble proceso": el modelo debería distinguir la respuesta inmediata (horas extra, derivar pacientes) de la política estructural (contratar o capacitar técnicos, cambiar la regla de agenda).
- Evitar los silos: un modelo solo de admisión puede optimizar la recepción y empujar la cola hacia los equipos o hacia el informe.

## Ver también
02-pensamiento-sistemico, 03-razonamiento-lazo-cerrado-y-abierto, 11-estructuras-dinamicas-recurrentes, 12-arquetipos-parte-II
