# AGENTS.md

Reglas para agentes que mantienen este repo. Lo demás (estructura, convenciones, cómo compilar) se deduce del repo, `git log` y `.github/workflows/hugo.yaml`.

- Este repo se hará público, con todo su historial: nunca agregues quizzes, soluciones de tareas, datos de holdout ni datos de alumnos, ni siquiera en un commit que luego se borre.
- No edites el submódulo `site/themes/hextra`; sobrescribe desde `site/layouts/`.
- Un cambio a una página de `curso/` va con su `.en.md` en el mismo commit. Las semanas de `site/content/semanas/` no se traducen mientras sean placeholders.
- `labs/` y el autograder aún no están definidos: no los diseñes ni crees estructura sin que se pida.
- Nunca commitees directo a `main`: rama y PR.
- PR corto con exactamente `## Why`, `## Decisions` (una línea por decisión, con su razón) y `## What changed` (una línea por cambio).
- Sin atribución a IA: ni `Co-Authored-By` ni pie "Generated with …".
