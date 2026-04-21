# ADR-004 EIS

## dec
todo consumidor de eventos debe ser idempotente.

## req
- `event_id`
- `idem_key`
- inbox o dedup store
- retry safe
- replay safe
- tests obligatorios

## imp
sin test de idempotencia, no hay merge.
