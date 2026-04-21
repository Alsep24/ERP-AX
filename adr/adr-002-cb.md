# ADR-002 CB

## dec
toda tarea usa `cb` congelado y firmado.

## req
- hashes duros
- versiones bloqueadas
- ttl
- señales de invalidación
- referencias de evidencia

## imp
si cambia contrato, schema, manifest o commit base, el `cb` caduca.
