# axp_op_v1

Paquete operativo v1 para AxiomaERP.

Objetivo:
- convertir el Startup Charter y la Fase Cero en artefactos reales,
- usar nombres cortos,
- gobernar por riesgo,
- mantener trazabilidad,
- permitir cambio de estructura sin perder control.

Reglas:
1. Los nombres de archivos y carpetas usan abreviaturas controladas.
2. Toda abreviatura vive en `dict_abr.md`.
3. La fuente de verdad operativa vive en `gov/`.
4. Las decisiones estructurales viven en `adr/`.
5. El MVP comercial y técnico vive en `prd/`.
6. La preparación de piloto vive en `pil/`.
7. Ningún agente opera sin `cb` válido y sin `pot` vigente.

Empiece por:
- `idx.md`
- `dict_abr.md`
- `gov/pot.yml`
- `gov/dmap.yml`
- `prd/mvp_otc.md`
- `pil/rdy_chk.md`
