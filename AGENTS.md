# AGENTS.md

Reglas para agentes que mantienen este repo. Lo demás (estructura, convenciones, cómo compilar) se deduce del repo, `git log` y `.github/workflows/hugo.yaml`.

- Este repo se hará público, con todo su historial: nunca agregues quizzes, soluciones de tareas, datos de holdout ni datos de alumnos, ni siquiera en un commit que luego se borre.
- No edites el submódulo `site/themes/hextra`; sobrescribe desde `site/layouts/`.
- Un cambio a una página de `curso/` va con su `.en.md` en el mismo commit. Las semanas de `site/content/semanas/` no se traducen mientras sean placeholders.
- Notas y diapositivas de la semana N solo usan lo visto hasta la semana N según `curso/temario.md`. No nombres ni te apoyes en modelos, métodos o conceptos de semanas posteriores (p. ej. ARIMA en la semana 1); la única excepción es el panorama del curso.
- En diapositivas, cada concepto nuevo lleva una ayuda visual (figura o esquema), no solo la ecuación.
- Material de más: planea cada semana para 1.5× el tiempo de teoría disponible (2 clases de 90 min = 270 min; resta 30 min si hay quiz; una clase si hay feriado, ver `curso/calendario.md`). Lo que pase del tiempo real va al final, bajo un encabezado "Material extra", en notas y diapositivas. El PR incluye una tabla con los minutos estimados por sección y el total.
- `labs/` y el autograder aún no están definidos: no los diseñes ni crees estructura sin que se pida.
- Nunca commitees directo a `main`: rama y PR.
- PR corto con exactamente `## Why`, `## Decisions` (una línea por decisión, con su razón) y `## What changed` (una línea por cambio).
- Sin atribución a IA: ni `Co-Authored-By` ni pie "Generated with …".
