---
fuente: 07-lazos-cerrados
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa)
capitulo: Módulo 7 — Lazos cerrados
paginas_pdf: 9
---
# Lazos cerrados: bucles de refuerzo (R) y de balance (B)

## Resumen
Analiza la dinámica de los bucles cerrados. Un bucle de refuerzo (R) produce crecimiento o caída exponencial; un bucle de balance (B) busca un equilibrio o una meta. Los ejemplos son los elefantes y los cazadores, y los zorros, conejos y vegetación (presa-predador). En este último caso, los dos lazos R empujan el crecimiento y los dos B imponen los límites; la estabilidad se verifica recorriendo el diagrama después de una perturbación. Termina con las reglas de clasificación: dos signos iguales dan R y opuestos dan B; en general, una cantidad par (o cero) de relaciones negativas da R y una impar da B.

## Conceptos clave
- **Lazo (bucle) cerrado**: estructura circular en la que la cadena causal vuelve a la variable de partida. Puede tener solo dos variables con influencia recíproca. (p. 1)
- **Bucle de refuerzo (R, o "+")**: las variables se alimentan mutuamente y se mueven en la misma dirección en cada vuelta, hacia arriba o hacia abajo. Da comportamiento exponencial (círculo virtuoso o vicioso). (p. 1–2, 4)
- **Bucle de balance (B, o "−")**: después de una vuelta, un aumento inicial termina en una disminución. Busca restablecer el equilibrio o alcanzar un objetivo; se activa solo cuando el sistema se aleja del equilibrio o de la meta y queda en reposo en ausencia de estímulos. (p. 4)
- **Nomenclatura**: letra R o B con subíndice (R1, R2, B1, B2), que es la convención del curso; la alternativa es "+"/"−". (p. 4)
- **Equilibrio poblacional**: se alcanza cuando las salidas (cazados) igualan a las entradas (crías). (p. 3)
- **Límite al crecimiento**: los lazos R empujan, pero los B, por escasez de alimento, ponen el techo; el crecimiento inicialmente exponencial converge a un equilibrio estable. (p. 4, 6)
- **Test de estabilidad cualitativo**: recorrer el diagrama ante una perturbación (por ejemplo, una camada récord de conejos) y ver si los lazos B devuelven el sistema al equilibrio. (p. 5)
- **Oscilaciones alrededor del equilibrio**: en mediciones mensuales aparecen oscilaciones aunque la tendencia sea estable. (p. 5)
- **El modo de funcionamiento lo da la combinación de lazos**: identificar todos los R y B es clave. (p. 6)
- **Regla para dos variables**: dos relaciones del mismo signo (++ o −−) forman un lazo R; de signo opuesto, un lazo B. (p. 6–7)
- **Regla general**: si el lazo tiene cero o una cantidad par de relaciones negativas, es R; si tiene una cantidad impar, es B. Basta contar las flechas negativas. (p. 7)

## Estructuras, diagramas y fórmulas
- **Fig. 1**: Elefantes en la reserva →+ Nacimientos →+ Elefantes. Lazo **R** de crecimiento exponencial. En Vensim, `Elefantes = INTEG(nacimientos - cazados, E0)`, con `nacimientos = Elefantes * tasa_natalidad`. (p. 1–2)
- **Fig. 2**: Elefantes →+ Cazadores y traficantes →− Elefantes. Lazo **B**: por debajo de cierto nivel de elefantes ya no conviene cazar y los cazadores se van. (p. 2)
- **Fig. 3**: sistema completo con R (nacimientos) y B (caza). Equilibrio cuando cazados = nacidos. (p. 3)
- **Fig. 4–5 (zorros, conejos, vegetación)**:
  - R1: Conejos →+ Nacimientos de conejos →+ Conejos
  - R2: Zorros →+ Nacimientos de zorros →+ Zorros
  - B1: Conejos →− Vegetación (alimento por conejo) →+ Natalidad de conejos →+ Conejos
  - B2 (predación, ver figura 5 en p. 5): más zorros implica menos conejos, y menos conejos implica menos alimento para los zorros y menos natalidad de zorros
  - La natalidad depende de la abundancia de alimento. En Vensim, la tasa de natalidad se escribe como lookup de alimento por individuo. (p. 3–5)
- **Fig. 6**: Ayudas a desempleados →− Gente trabajando →− Ayudas. Dos negativos forman un **R** (círculo vicioso hasta que nadie trabaja). Es parcial, pero aparecería en un diagrama más completo. (p. 6–7)

## Reglas prácticas y errores comunes
- No asumir que una relación negativa vuelve balanceador al lazo: hay que contar todas las negativas (−− es R). (p. 6–7)
- Para lazos largos, aplicar la regla de los signos en lugar de recorrer flecha por flecha. (p. 7)
- Nombrar y numerar los lazos (R1, B1…) para comunicar el modelo. (p. 4)
- Validar la estabilidad "mentalmente" con una perturbación antes de modelar matemáticamente. (p. 5)
- Referencias de convenciones: Lane (2008), Schaffernicht (2010); glosario: Ford (2019). Lectura: Sterman (2000) cap. 5, pp. 141–163. (p. 7–8)

## Ejemplos y casos del texto
- Elefantes en una reserva sin amenazas: R exponencial. (p. 1)
- Cazadores y traficantes de marfil: B. (p. 2)
- Zorros, conejos y vegetación: dos R, dos B, equilibrio estable con oscilaciones. (p. 3–6)
- Perturbación por buenas lluvias (camada récord): test de estabilidad. (p. 5)
- Ayudas por desempleo y empleo: dos negativos forman un R. (p. 6–7)

## Aplicación a DiagnoSim
- **R1 Reputación–derivaciones**: Estudios bien informados → Reputación → Derivaciones → Estudios. **B1 Capacidad**: Derivaciones → Backlog de turnos → Demora para conseguir turno → (−) Derivaciones/aceptación de pacientes. El análogo presa-predador es que la demora "come" la demanda.
- **Equilibrio**: el backlog es estable cuando turnos agendados por día = estudios realizados por día (salida). `Backlog = INTEG(turnos_otorgados - estudios_realizados - cancelaciones, B0)`.
- **Test de perturbación**: subir la demanda un 20% durante una semana (campaña de prevención, brote) y verificar que el modelo regrese al equilibrio y muestre las oscilaciones esperables en la espera y el backlog.
- **Clasificar contando signos**: Ausentismo de técnicos →− Técnicos presentes →− (más técnicos, menos) Presión →+ Ausentismo. Son dos relaciones negativas (par), así que es un lazo **R** (círculo vicioso de burnout), aunque contenga flechas negativas. El agente debe clasificar cada lazo contando las negativas.

## Ver también
05-lazos-causales, 06-retroalimentacion, 08-mapas-de-lazos-causales, 09-estructuras-dinamicas-fundamentales
