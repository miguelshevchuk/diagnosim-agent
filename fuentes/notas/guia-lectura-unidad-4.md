---
fuente: guia-lectura-unidad-4
autor: Cátedra ITBA
obra: Pensamiento Sistémico para el Planeamiento Estratégico — guía de lectura
capitulo: Unidad 4 — Diseño de Modelos y Simuladores
paginas_pdf: 1
---
# Guía de lectura, Unidad 4: Diseño de modelos y simuladores

## Resumen
Guía de una página. Fija el foco de la unidad: el flujo de trabajo para construir modelos, la validación de su robustez y la experimentación con decisiones gerenciales mediante simuladores. Asigna Sterman caps. 3 (proceso de modelado) y 21 (validación y testeo) y Senge cap. 17 (micromundos). No formula preguntas explícitas.

## Conceptos clave
- **Proceso de modelado (Sterman cap. 3)**: flujo de trabajo para diseñar un modelo desde cero, desde la conceptualización del problema hasta su formulación y evaluación. (p. 1)
- **Validación y testeo (Sterman cap. 21, "Truth and Beauty")**: metodologías de validación y análisis de sensibilidad para someter el modelo a pruebas de estrés y demostrar su solidez estructural en condiciones extremas. Es lo que da credibilidad técnica. (p. 1)
- **Micromundos (Senge cap. 17)**: simuladores que comprimen el tiempo y el espacio para experimentar políticas sin riesgo financiero y consolidar el aprendizaje estratégico frente a "sistemas de problemas" cambiantes. (p. 1)

## Lecturas asignadas
| Lectura | Contenido | Para qué |
|---|---|---|
| Sterman (2000), *Business Dynamics*, cap. 3 | The Modeling Process | Flujo de trabajo, de la conceptualización a la evaluación |
| Sterman (2000), cap. 21 | Truth and Beauty: Validation and Model Testing | Validación, sensibilidad, condiciones extremas |
| Senge (1990), *La Quinta Disciplina*, cap. 17 | Micromundos: la tecnología de la organización inteligente | Propósito de los simuladores para el aprendizaje |

## Preguntas que plantea (implícitas)
- ¿Cuáles son los pasos para construir un modelo desde cero? (Sterman cap. 3)
- ¿Cómo demostrar que un modelo es creíble y robusto (sensibilidad, condiciones extremas)? (Sterman cap. 21)
- ¿Para qué sirve un simulador en la gestión, y cómo permite aprender sin riesgo? (Senge cap. 17)

## Estructuras, diagramas y fórmulas
- Sin diagramas ni fórmulas. Vincula con "sistema de problemas" (Ackoff, módulo 01). (p. 1)

## Reglas prácticas y errores comunes
- Todo modelo debe pasar pruebas de estrés y condiciones extremas antes de usarse para decidir. (p. 1)
- El simulador es una herramienta de aprendizaje y experimentación de políticas, no solo de predicción. (p. 1)

## Ejemplos y casos del texto
- Ninguno concreto; solo la descripción de las lecturas. (p. 1)

## Aplicación a DiagnoSim
- **Flujo de trabajo del agente** (Sterman cap. 3): (1) articular el problema (por ejemplo, la demora de informes creció de 48 h a 5 días en un año) con modos de referencia y horizonte; (2) hipótesis dinámica (CLD); (3) formulación en Vensim (stocks INTEG, flujos, lookups); (4) testeo; (5) diseño y evaluación de políticas.
- **Tests de condiciones extremas** (Sterman cap. 21): con cero técnicos, los estudios realizados deben ser cero; con demanda cero, el backlog debe vaciarse sin quedar negativo; con un equipo fuera de servicio, la capacidad debe caer. Análisis de sensibilidad de la tasa de ausentismo, el tiempo por estudio y el tiempo de contratación.
- **Micromundo**: DiagnoSim como simulador para que la gerencia pruebe políticas (sobreturnos, telerradiología, un nuevo equipo, recordatorios) sin riesgo real.

## Ver también
guia-lectura-unidad-3, 01-introduccion-sistemas-complejos, 08-mapas-de-lazos-causales
