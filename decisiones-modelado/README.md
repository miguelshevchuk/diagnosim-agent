# Decisiones de modelado: DiagnoSim

Un archivo por stock de `modelos/DIAGNOSTICO POR IMAGENES.mdl`, con sus entradas, salidas y dependencias, y el **porqué** de cada decisión. Las reglas de dibujo están en `skills/convenciones-modelado/SKILL.md` y el contexto general en `CLAUDE.md`.

Estado: modelo **estructural**. Todas las ecuaciones son `A FUNCTION OF(...)`, sin valores ni unidades. Las variables entre `< >` son sombras de stocks de otro sector.

## Decisiones generales
- **Se trabaja sobre el modelo del equipo** (`DIAGNOSTICO POR IMAGENES.mdl`). El v0 que generó el agente a partir del pizarrón (`modelos/v0`) quedó descartado.
  - *Por qué:* el equipo ya tenía su propia estructura, con competencia y calidad de equipos, y prefirió completarla.
- **Primero el proceso base, después las palancas.** La propuesta del TP (automatización e IA) queda para una etapa posterior.
  - *Por qué:* antes de decidir qué cambiar hay que representar cómo funciona hoy la clínica.
- **Interpretación del pizarrón (semana del 23/11):**
  - OBS = obras sociales, que sirven para derivaciones.
  - El stock de arriba = laboratoristas (técnicos).
  - Los stocks P/A son una forma de objetivar el prestigio y quedan afuera por ahora.
  - El lazo dibujado alrededor de pacientes = después del turno, el paciente vuelve a ser potencial.

- **Reacomodo del diagrama (12/12):** solo cambiaron posiciones y tamaños. El ancho de cada caja se calculó para que no se corten palabras, y el diagrama se abrió un 20 %.
  - *Por qué:* lo pidió el equipo, para que se lea.

## Stocks
| Sector | Archivo |
|---|---|
| Pacientes | [pacientes-potenciales](pacientes-potenciales.md) · [pacientes](pacientes.md) · [pacientes-de-la-competencia](pacientes-de-la-competencia.md) · [ex-pacientes-que-nos-abandonaron](ex-pacientes-que-nos-abandonaron.md) |
| Personal | [tecnicos-y-laboratoristas](tecnicos-y-laboratoristas.md) · [personal-administrativo](personal-administrativo.md) · [comerciales](comerciales.md) |
| Derivantes | [medicos-referentes](medicos-referentes.md) · [obras-sociales](obras-sociales.md) |
| Recursos | [infraestructura-edilicia](infraestructura-edilicia.md) · [equipos](equipos.md) · [calidad-de-los-equipos](calidad-de-los-equipos.md) · [tipos-de-practicas](tipos-de-practicas.md) · [insumos](insumos.md) |
| Finanzas | [caja](caja.md) |
