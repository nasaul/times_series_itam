# AGENTS.md

Reglas para agentes que mantienen este repo. Lo demás (estructura, convenciones, cómo compilar) se deduce del repo, `git log` y `.github/workflows/hugo.yaml`.

- `curso/pendientes.md` es local a propósito: nunca lo commitees.
- No edites el submódulo `site/themes/hextra`; sobrescribe desde `site/layouts/`.
- Un cambio a una página de `curso/` va con su `.en.md` en el mismo commit. Las semanas de `site/content/semanas/` no se traducen mientras sean placeholders.
- `labs/` y el autograder aún no están definidos: no los diseñes ni crees estructura sin que se pida.
- Nunca commitees directo a `main`: rama y PR.
- PR corto con exactamente `## Why`, `## Decisions` (una línea por decisión, con su razón) y `## What changed` (una línea por cambio).
- Sin atribución a IA: ni `Co-Authored-By` ni pie "Generated with …".
