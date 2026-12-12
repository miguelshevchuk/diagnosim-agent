# INSUMOS

Materiales consumibles (contraste, descartables, placas, etc.).

## Entradas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Nuevos insumos** (desde una nube) | `<INFRAESTRUCTURA EDILICIA>`, `<TIPOS DE PRÁCTICAS>` | Los insumos necesarios dependen del tamaño de la clínica y de las prácticas que se ofrecen. |

## Salidas
| Flujo | Depende de | Por qué |
|---|---|---|
| **Insumos ya no necesarios** (hacia una nube) | `<INFRAESTRUCTURA EDILICIA>`, `<TIPOS DE PRÁCTICAS>` | Si se achica la estructura o se deja una práctica, sobran insumos. |

## Decisiones
- Se descartó la propuesta inicial del agente (compra según pacientes y stock deseado, consumo por práctica, vencidos).
- Suma a **Gastos**.
