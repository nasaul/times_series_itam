# AGENTS.md

Reglas para agentes que mantienen este repo. Lo demás (estructura, convenciones, cómo compilar) se deduce del repo, `git log` y `.github/workflows/hugo.yaml`.

- Este repo se hará público, con todo su historial: nunca agregues quizzes, soluciones de tareas, datos de holdout ni datos de alumnos, ni siquiera en un commit que luego se borre.
- No edites el submódulo `site/themes/hextra`; sobrescribe desde `site/layouts/`.
- Un cambio a una página de `curso/` va con su `.en.md` en el mismo commit. Las semanas de `site/content/semanas/` no se traducen mientras sean placeholders.
- Notas y diapositivas de la semana N solo usan lo visto hasta la semana N según `curso/temario.md`. No nombres ni te apoyes en modelos, métodos o conceptos de semanas posteriores (p. ej. ARIMA en la semana 1); la única excepción es el panorama del curso.
- En diapositivas, cada concepto nuevo lleva una ayuda visual (figura o esquema), no solo la ecuación.
- Las diapositivas cuentan una historia: cada una retoma la anterior y prepara la siguiente (una frase de enlace basta). Si cambia el tema, abre una diapositiva separadora numerada "Tema <semana>.<n> <título>", p. ej. "Tema 1.1 Repaso de probabilidad y estadística".
- Las notas son exhaustivas: todo el desarrollo de cada resultado, paso a paso, sin recortar por tiempo. El presupuesto de tiempo aplica solo a las diapositivas, que muestran resultados y figuras y remiten a la sección de las notas con la derivación.
- Material de más en las diapositivas: planéalas para 1.5× el tiempo de teoría disponible (según `curso/calendario.md`: semana normal 180 min → planea 270; con quiz 150 → 225; con feriado 90 → 135). El material de más va dentro de la sección a la que pertenece, al final de esa sección y sin ninguna marca visible; no hay secciones de extra aparte. El PR incluye una tabla con los minutos estimados por sección (núcleo y extra), los totales y qué diapositivas son extra.
- `labs/` y el autograder aún no están definidos: no los diseñes ni crees estructura sin que se pida.
- Nunca commitees directo a `main`: rama y PR.
- PR corto con exactamente `## Why`, `## Decisions` (una línea por decisión, con su razón) y `## What changed` (una línea por cambio).
- Sin atribución a IA: ni `Co-Authored-By` ni pie "Generated with …".
