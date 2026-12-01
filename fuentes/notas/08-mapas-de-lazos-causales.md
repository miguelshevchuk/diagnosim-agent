---
fuente: 08-mapas-de-lazos-causales
autor: Cátedra ITBA (J. Fantin)
obra: Pensamiento Sistémico para el Planeamiento Estratégico — material de cátedra (figuras de Fantin, *Dinámica Empresarial*, en prensa; Fig. 1 adaptada de Sterman 2000, p. 187)
capitulo: Módulo 8 — Mapas de lazos causales
paginas_pdf: 10
---
# Mapas (diagramas) de lazos causales y límites del sistema

## Resumen
Presenta el mapa de lazos causales (diagrama causal o CLD) para sistemas con muchos bucles. Toma como ejemplo el sistema de tránsito y transporte público adaptado de Sterman, establece la convención de colores de la cátedra y describe la construcción participativa del mapa, comparada con un identikit. La mayor parte del módulo trata de cómo delimitar el sistema: qué variables son internas (las que participan de lazos de retroalimentación), cuáles son exógenas y cuáles son efectos externos. Advierte el riesgo de declarar exógeno algo que no lo es y en qué casos se justifica excluir variables (horizonte temporal, urgencia).

## Conceptos clave
- **Mapa / diagrama de lazos causales (CLD)**: representación gráfica de las principales relaciones causales y lazos de retroalimentación de un sistema, que sirve para entender su dinámica ante estímulos. (El texto traduce CLD como "Closed Loop Diagram"; en la bibliografía es *Causal Loop Diagram*.) (p. 1)
- **Las "cuatro letras" del alfabeto**: leer una relación causal, interpretar su signo, asignar polaridad a un lazo e interpretar las marcas de demora. Con eso se puede leer cualquier mapa. (p. 1)
- **Punto de partida**: la variable cuyo comportamiento se quiere entender o controlar; desde ahí se trazan las causas. (p. 2)
- **Alcance cualitativo**: no da resultados numéricos, pero permite anticipar comportamientos y suele bastar para decisiones estratégicas. La respuesta precisa requiere un modelo cuantitativo. (p. 2–3)
- **Lazos que compiten en una variable común**: el resultado depende de su fuerza relativa. Activar el R (por ejemplo, con crédito para expandir la red) puede superar el freno del B. (p. 3)
- **Convención de colores de la cátedra**: relaciones + en verde; relaciones − en rojo; R en verde; B en rojo. Siempre se mantienen los signos por accesibilidad y pantallas monocromas. Otros autores usan azul y rojo, o "s"/"o". (p. 4)
- **Construcción participativa**: equipos interdisciplinarios guiados por un experto, con aportes de miembros de la organización y de actores externos (proveedores, clientes, usuarios, gobierno). Funciona como un identikit: cada testigo aporta un fragmento y el especialista integra. (p. 4–5)
- **Rol del facilitador**: adoptar un punto de vista equidistante y evitar que los sesgos e intereses de cada grupo se filtren; ningún mapa es totalmente neutro. (p. 5)
- **Compromiso entre detalle y utilidad**: el novato intenta incluirlo todo, pero la perfección es imposible. (p. 5)
- **Delimitación del sistema**: es el primer paso y quizás la decisión más difícil (por ejemplo, la empresa más proveedores, clientes, municipio, vecinos y transportistas). No hay un método único; depende del problema. (p. 5–6)
- **Criterio de interacción mutua**: dentro del límite quedan las variables que intercambian causalidad, directa o indirecta, en lazos de retroalimentación. (p. 6)
- **Factor exógeno**: variable externa que influye en el sistema sin recibir retroalimentación de él (F); se toma como dato o variable independiente. (p. 7)
- **Efecto externo**: variable afectada por el sistema que no lo retroalimenta (G). (p. 7)
- **Externa no es ignorable**: una variable exógena que causa el comportamiento del sistema debe incluirse en el análisis como entrada. (p. 7)
- **Riesgo principal**: declarar exógeno algo endógeno implica renunciar a controlarlo; también se subestiman los efectos de nuestras acciones. (p. 7–8)
- **El límite define la responsabilidad**: trazar la línea define qué está bajo nuestra responsabilidad. (p. 8)
- **Exclusiones justificadas**: variables cuyos efectos caen fuera del horizonte temporal relevante, o decisiones urgentes en las que se aceptan conscientemente costos futuros (médico de emergencias, concesión al sindicato). (p. 8–9)
- **Relaciones de segundo orden**: se pueden desestimar en evaluaciones cualitativas, pero toda omisión debe estar justificada. (p. 9)

## Estructuras, diagramas y fórmulas
- **Fig. 1 (tránsito y transporte, adaptada de Sterman p. 187)**: mapa con varios lazos R y B sin identificar (ver figura 1 en p. 2). Incluye autopistas, migraciones internas, radicación de industrias y transporte público. (p. 2)
  - **Lazo B**: Tamaño y calidad de la red →+ Costo de operación →+ Déficit →− Tamaño y calidad de la red (dos + y un −). (p. 3)
  - **Lazo R (Fig. 2)**: Tamaño y calidad de la red →+ Cobertura y calidad de la oferta →− Atractivo de manejar →− Uso del transporte público →+ Ingresos →− Déficit →− Tamaño y calidad de la red. Tiene cuatro relaciones negativas (par), así que es R (círculo virtuoso). (p. 3)
- **Fig. 3 (límites)**: A, B, C, D y E se influyen mutuamente dentro de una línea punteada. F → A (exógena, sin retorno); B → G (efecto externo, sin retorno). (p. 6–7)
- **Fig. 4**: igual a la Fig. 3, pero con retroalimentación desde F y hacia G, que pasan a ser endógenas (ver figura 4 en p. 8).
- Correspondencia con Vensim: una variable exógena es una constante, un dato o una serie temporal (lookup en el tiempo, `RAMP`, `STEP`, `PULSE`, datos); una endógena está calculada dentro de los lazos. Un efecto externo es una variable de salida o indicador sin flechas de vuelta.

## Reglas prácticas y errores comunes
- Empezar por la variable de interés y rastrear las causas hacia atrás. (p. 2)
- Usar colores y, además, signos. (p. 4)
- Construir el mapa con todos los actores, pero filtrar intereses y sesgos. (p. 4–5)
- No buscar la exhaustividad: priorizar los lazos de intensidad relevante. (p. 5, 9)
- Test de límite: ¿la variable recibe retroalimentación del sistema? Si sí, va adentro; si solo entra o solo sale, va afuera como exógena o efecto externo. (p. 6–7)
- Antes de declarar algo exógeno, preguntar si nuestras acciones lo afectan. El ejemplo del chacarero: la lluvia es exógena; la plaga por mala aplicación es interna; el producto fallado es externo, salvo que lo haya comprado sospechosamente barato y sin factura. (p. 7–8)
- Justificar cada variable o lazo omitido. (p. 9)
- Lectura: Sterman (2000) cap. 5, pp. 163–190. (p. 9)

## Ejemplos y casos del texto
- Sistema de tránsito y transporte público: lazos B (déficit) y R (uso que reduce el déficit). (p. 2–3)
- Identikit: construcción colectiva del mapa. (p. 4)
- Intereses en pugna (automovilistas, ambientalistas, desarrolladores de shoppings): sesgos que el facilitador debe neutralizar. (p. 5)
- Empresa y sus límites (proveedores, municipio, vecinos): expansión del límite. (p. 5–6)
- El aleteo de la mariposa: hace falta un límite. (p. 6)
- Chacarero (lluvia, plagas, producto barato sin factura): exógeno contra endógeno. (p. 8)
- Médico de emergencias y concesión sindical: exclusión consciente por urgencia. (p. 9)

## Aplicación a DiagnoSim
- **Variable de partida**: por ejemplo, "Demora de entrega de informes" o "Tiempo de espera en sala". Desde ahí trazar las causas: informes pendientes, médicos informantes, estudios realizados, técnicos, equipos, agenda.
- **Límite**: endógenas son agenda/backlog, pacientes en espera, equipos operativos, técnicos e informantes (si hay contratación o rotación), reputación y derivaciones. Exógenas típicas: la demanda epidemiológica de base, los aranceles de obras sociales, la disponibilidad de médicos en el mercado laboral y las regulaciones. Efectos externos: la carga de trabajo del médico derivante o el impacto en la salud del paciente.
- **Riesgo de falsa exogeneidad**: tratar el ausentismo de pacientes como dato fijo, cuando depende de la anticipación del turno y de los recordatorios (es endógeno a la política de agenda). Lo mismo con la "demanda", que depende de la reputación y de la demora.
- **Construcción participativa**: sumar al jefe de técnicos, a admisión, a los médicos informantes, a la gerencia comercial, a los derivantes y a los pacientes. Cada uno ve un tramo (identikit).
- **Colores**: si DiagnoSim genera CLDs, usar verde para + y para R, rojo para − y para B, y siempre mostrar el signo.
- En Vensim: las exógenas, como constantes o series (`STEP` para simular un shock de demanda); las endógenas, dentro de lazos con stocks INTEG.

## Ver también
05-lazos-causales, 07-lazos-cerrados, 04-sistemas-y-modelos-mentales, 09-estructuras-dinamicas-fundamentales
