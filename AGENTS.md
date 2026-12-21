# AGENTS.md

Guía para agentes que mantienen este repositorio (curso de Series de Tiempo, ITAM).
No es material para estudiantes.

## Estructura

| Ruta | Qué hay | Quién la toca |
|---|---|---|
| `curso/` | Diseño del curso: `_index`, `temario`, `calendario`, `evaluacion`, `articulos`. Cada página en español `X.md` y en inglés `X.en.md`. | Contenido del profesor; los agentes editan solo lo que se les pida. |
| `curso/pendientes.md` | Lista de pendientes. Está en `.gitignore` y excluida del sitio: nunca se commitea. | Solo local. |
| `site/` | Sitio Hugo + Hextra. Config en `site/hugo.yaml`; `curso/` se monta como `content/curso` (`module.mounts`), no se mueve. | Infraestructura del sitio. |
| `site/content/semanas/NN-slug/` | Una carpeta por semana: `index.md` (notas) y `slides.md` (diapositivas separadas por `---`), más figuras. `outputs: [html, slides]` en el front matter. | Contenido semanal. |
| `site/layouts/` | `page.slides.html` (genera `slides.html` con reveal.js), parciales en `_partials/` (`custom/head-end.html`, `utils/lang-link.html`). | Infraestructura. |
| `site/assets/css/`, `site/static/css/` | Tema visual de notas (`custom.css`) y diapositivas (`slides.css`, `chroma.css`). | Infraestructura. |
| `site/themes/hextra` | Tema como submódulo git. No editar; sobrescribir desde `site/layouts/`. | — |
| `.github/workflows/hugo.yaml` | Compila en PRs; en push a `main` además despliega a GitHub Pages. | Infraestructura. |

Sitio publicado: https://nasaul.github.io/times_series_itam/

## Idiomas

- Español por defecto; la versión en inglés es el mismo archivo con sufijo `.en.md`.
- Todo cambio a una página en español de `curso/` se refleja en su `.en.md` **en el mismo commit**.
- Las semanas de `site/content/semanas/` no se traducen mientras sean placeholders (dummy).

## Vista previa local

```bash
git submodule update --init --recursive
hugo server --source site        # http://localhost:1313/times_series_itam/
```

Requiere Hugo **extended**; CI usa la 0.169.0. Para comprobar que compila igual que en CI:

```bash
hugo --source site --gc --minify
```

## Commits y PRs

- Mensajes de commit en español y descriptivos, con prefijo de área cuando aplica
  (p. ej. `Curso: …`, `CI: …`, `README: …`). Ver `git log`.
- Nunca commitear directo a `main`: rama desde `main` y PR.
- Descripción del PR corta, con exactamente tres encabezados, en este orden:
  `## Why`, `## Decisions` (una línea por decisión, con su razón), `## What changed` (una línea por cambio).
- Sin atribución a IA en ningún lado: ni `Co-Authored-By`, ni pie "Generated with …".

## Aún no definido

- Carpeta `labs/` (laboratorios).
- Autograder / calificación automática.

No los diseñes ni crees estructura para ellos sin que se pida.
