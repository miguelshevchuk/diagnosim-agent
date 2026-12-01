---
fuente: 03-razonamiento-lazo-cerrado-y-abierto
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa)
capitulo: Módulo 3 — Razonamiento de lazo abierto y cerrado
paginas_pdf: 7
---
# Razonamiento de lazo abierto y de lazo cerrado

## Resumen
Distingue dos formas de razonar. La de lazo abierto es lineal: acción → resultado esperado, sin retroalimentación. La de lazo cerrado reconoce que los efectos vuelven sobre las variables de decisión. El texto lo ilustra con dos casos: un conflicto gremial que escala por las sanciones y una firma de software que pierde clientes y programadores cuando la carga supera su capacidad. La conclusión es que para un cambio sostenible hay que cambiar el modelo mental y la estructura (por ejemplo, la capacidad), no empujar el síntoma. El razonamiento abierto sigue siendo válido cuando hay urgencia o se eligió conscientemente después de pesar costos y beneficios.

## Conceptos clave
- **Razonamiento de lazo abierto**: cadena causal lineal; supone que la única consecuencia de la decisión es el resultado buscado y se enfoca en el síntoma. (p. 1)
- **Razonamiento de lazo cerrado**: incorpora los lazos de retroalimentación que se cierran sobre las variables del inicio de la decisión. (p. 2)
- **Flecha causal y polaridad**: la flecha va de causa a efecto. Un "+" en la punta indica que ambas variables se mueven en el mismo sentido; un "−", en sentido opuesto. (p. 1–2, 4–5)
- **Balance de lazos**: el comportamiento de la variable resulta de la puja entre un lazo que escala (reforzador) y otro que alivia (compensador). (p. 2)
- **Legitimidad del lazo abierto**: es razonable bajo urgencia o cuando se eligió tras un análisis de costo-beneficio entre consecuencias mediatas e inmediatas. El problema es usarlo por desconocer el sistema. (p. 3)
- **Estructura → comportamiento**: para cambiar patrones de forma sostenible hay que cambiar el modelo mental y la estructura, que generan nuevos patrones. (p. 5)
- **Nuevo equilibrio**: sin intervención estructural, el sistema se reacomoda en un equilibrio más bajo (menos clientes) compatible con la capacidad. Con la intervención (tecnología, entrenamiento), el equilibrio sube. (p. 5–6)
- **Multicausalidad**: el pensador sistémico parte de suponer múltiples actores y estímulos, no una causa única. (p. 3)

## Estructuras, diagramas y fórmulas
- **Fig. 1 (lazo abierto)**: Sanciones → (esperado) fin del conflicto. (p. 1)
- **Fig. 2 (primer lazo)**: Sanciones →+ Enojo de trabajadores y sindicato →+ Nivel de conflicto →+ Sanciones. Lazo **reforzador** de escalada; la gerencia responde redoblando las sanciones. (p. 1–2)
- **Fig. 3 (modelo completo)**: se agrega Sanciones →+ Preocupación de las familias →+ Deseo de abandonar la lucha →− Nivel de conflicto. Forma un lazo **compensador** que compite con el reforzador. (p. 2)
- **Fig. 4 (firma de software)**: Campaña →+ Clientes →+ Trabajo pendiente →+ Presión de trabajo; Programadores →− Presión de trabajo; Presión →+ Errores →− Calidad →+ Clientes (lazo **B**: la pérdida de clientes limita la presión). Presión →+ Renuncias →− Programadores →− Presión (lazo **R** de renuncias). (p. 4–5)
  - Formulación: Presión de trabajo = Trabajo pendiente / Programadores. En Vensim, `Presion = Trabajo pendiente / MAX(Programadores, 1)`; Programadores como stock INTEG(contrataciones − renuncias), con renuncias = f(Presión) mediante un lookup. (p. 4)
- **Fig. 5 (solución)**: se agregan Herramientas tecnológicas y Entrenamiento, que suben la capacidad efectiva (productividad), bajan la presión para la misma cantidad de clientes y elevan el equilibrio. (p. 5–6)

## Reglas prácticas y errores comunes
- Antes de actuar, preguntarse qué retroalimentaciones puede disparar la acción sobre las variables que se quieren controlar. (p. 2)
- Ojo con redoblar la apuesta: si la intervención no funciona, una mente de lazo abierto la intensifica y alimenta el lazo R. (p. 2)
- Buscar patrones históricos: que la pérdida de clientes coincida con picos estacionales de carga y con renuncias revela la estructura. (p. 4)
- Empujar la demanda sin capacidad es contraproducente; hay que intervenir sobre la capacidad o la productividad. (p. 5)

## Ejemplos y casos del texto
- Huelga y sanciones: lazo abierto contra lazo cerrado; escalada y alivio vía las familias. (p. 1–2)
- Firma de software: la campaña comercial genera presión, errores, pérdida de calidad y de clientes, y renuncias de los mejores programadores. (p. 4–5)
- Solución con tecnología y entrenamiento: sube la capacidad y el equilibrio. (p. 5–6)
- Lecturas: Sterman (2000) cap. 1, pp. 3–12; Morecroft (2015) cap. 2, pp. 31–40; video de Sterman. (p. 3, 6)

## Aplicación a DiagnoSim
- El caso de software se traslada casi uno a uno: Pacientes agendados (o derivaciones) → Estudios pendientes de informe → **Presión sobre los médicos informantes** = Informes pendientes / Médicos disponibles. Más presión trae más errores o informes de baja calidad y más reclamos o repeticiones, que reducen la reputación y las derivaciones (lazo B). Más presión también trae renuncias o ausentismo de médicos y técnicos, menos dotación y aún más presión (lazo R).
- Equivalente en sala de equipos: Presión de técnicos = estudios agendados por hora / técnicos por turno. La presión aumenta los estudios repetidos por mala adquisición, lo que suma carga (R oculto).
- Política "lazo abierto" típica: abrir sobreturnos o hacer una campaña con obras sociales sin ampliar capacidad. Política estructural (Fig. 5): IA o plantillas de informe, capacitación, otro equipo o turno extendido, que elevan el equilibrio.
- Test para el agente: si la respuesta propuesta solo actúa sobre la demanda, verificar que el modelo tenga cerrados los lazos de calidad y dotación.

## Ver también
05-lazos-causales, 06-retroalimentacion, 07-lazos-cerrados, 08-mapas-de-lazos-causales, 04-sistemas-y-modelos-mentales
