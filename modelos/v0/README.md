# DiagnoSim: modelo base v0 (pizarrón)

Primera versión del **proceso base** de la clínica, transcripta del pizarrón (`../insumos/pizarron-semana-2026-11-23.png`). Todavía **no** incluye automatización ni IA (propuesta del TP): primero tiene que funcionar la base.

- Archivo: `diagnosim_base_v0.mdl` (abrir en Vensim → Model > Check Model y Units Check).
- Horizonte: 60 meses, TIME STEP 0,125 mes.
- Parámetros: **valores ilustrativos** elegidos para que el modelo arranque en equilibrio. Hay que reemplazarlos por datos reales.

## Estructura (12 stocks)

| Sector | Stock | Entra | Sale | Lógica |
|---|---|---|---|---|
| Capacidad física | Obra en curso → **Infraestructura edilicia** (m²) | Decisión de construir para ampliar | Construcción (DELAY3, 18 meses) | Se construye si los equipos requeridos no entran en los m² existentes + en obra |
| | Equipos en camino → **Equipos** | Pedido de equipos | Compra (DELAY3, 6 meses) / Retiro (vida útil 120 meses) | Pedido = reposición + MIN(**Déficit global**, espacio libre) / tiempo de decisión |
| | **Laboratoristas** (técnicos) | Contratación | Egreso (permanencia 48 meses) | Cierran la brecha con 4 técnicos por equipo |
| Demanda | **Personal comercial** | Contratación | Egreso | Genera visitas a médicos |
| | **Médicos derivantes** | Alta (visitas × efecto de la visita × prestigio × mercado libre) | Baja (relación media 36 meses) | |
| | **Obras sociales** | Nuevos convenios | Bajas | Fuente de derivaciones |
| Pacientes | **Pacientes potenciales** | Derivaciones (médicos + OBS) + **Retorno** | Atendidos / A otros centros | Lazo del pizarrón: el atendido vuelve a ser potencial (30 %, ~12 meses) |
| Prestigio | **Prácticas ofrecidas** (provisorio) | Incorporación | — | Suma al atractivo |
| | **Prestigio** (intangible) | Ajuste hacia el atractivo (12 meses) | — | Atractivo = demora normal / demora real (tope 1,5) × efecto prácticas |
| Caja | **Caja** | Ingresos (atendidos × precio) | Egresos (salarios + fijos + equipos + obra) | |

**Capacidad de atención** = MIN(equipos × 600, laboratoristas × 160) pacientes/mes: manda el recurso más escaso.

## Lazos principales
- **R1 Prestigio:** menos demora → más atractivo → más prestigio → más derivaciones → más demora (cuando la capacidad no alcanza, este R se vuelve B: **límites al éxito**).
- **B1 Capacidad:** más pacientes potenciales → más atención deseada → déficit → pedido de equipos → más capacidad → menos pacientes en espera.
- **B2 Fuga:** más demora → más pacientes a otros centros.
- **R2 Retorno:** más atendidos → más retornos → más potenciales.
- **B3 Espacio:** los equipos quedan limitados por los m²; ampliar tarda 18 meses (posible **crecimiento y subinversión**).

## Decisiones de modelado (con fuente)
- Pedidos y obras con **línea de suministro** (stocks "en camino"/"en obra") para no sobre-pedir: sin ella, en la primera prueba se compraban equipos que no entraban en el edificio. Ver `fuentes/notas/sterman-business-dynamics-cap06-stocks-and-flows.md` (conservación, demoras de material) y `warren-strategic-management-dynamics-cap06.md` (pipelines).
- Prestigio como stock intangible que se ajusta con demora: `warren-strategic-management-dynamics-cap09.md`, `sterman-business-dynamics-cap06…` (stocks intangibles).
- Ajustes de primer orden con constantes de tiempo explícitas: `sterman-business-dynamics-cap08-closing-the-loop.md`.

## Tests realizados (simulación con PySD, Sterman cap. 21)
| Test | Resultado |
|---|---|
| Equilibrio inicial | ✔ Todo constante 60 meses (6000 pacientes/mes, demora 0,5 mes) |
| Escalón +20 % de demanda (mes 6) | ✔ La demora sube a 0,65 mes, el prestigio cae a 0,89 y se fuga demanda; se compran equipos y se amplía el edificio; a los 3 años, la capacidad queda un 30 % arriba y el prestigio se recupera |
| Demanda ×3 | ✔ Crece hasta el límite de espacio, construye y se estabiliza; la caja queda muy negativa (no hay restricción financiera) |
| Demanda −90 % | ✔ Sin valores negativos; ⚠ los equipos no se reducen y la caja se hunde |
| 0 técnicos por equipo | ✔ Los laboratoristas caen por egreso y la atención cae con ellos |
| TIME STEP a la mitad | ✔ Diferencias < 1 % |

## Limitaciones conocidas / próximos pasos
1. **Parámetros** inventados: reemplazar con datos de la clínica (volúmenes, dotación, tiempos, precios).
2. **Prácticas ofrecidas**: interpretación provisoria del stock "Prácticas" del pizarrón (cartera de tipos de estudio). Confirmar.
3. Falta **Personal administrativo** (estaba en el pizarrón sin flujos).
4. Faltan **médicos informantes** y **estudios pendientes de informe** (la práctica termina con el informe).
5. Sin restricción financiera: la compra y la obra no dependen de la caja.
6. Agregado: todos los equipos y prácticas juntos (RM, TC, eco, RX). Desagregar si hace falta.
7. No se usan los stocks P/A del pizarrón (objetivización del prestigio: queda para más adelante).

## Regenerar
`../herramientas/build_spec.py` arma la especificación (`diagnosim_base_v0.json`), el generador de vensim-mcp produce las ecuaciones y `../herramientas/sketch.py` arma el diagrama. `sim.py` corre los tests con PySD.
