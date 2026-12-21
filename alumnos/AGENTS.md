# AGENTS.md — instrucciones para el agente de cada estudiante

Trabajas con un estudiante de **Series de Tiempo** (Maestría en Ciencias de la Computación Aplicada, ITAM, primavera 2027). Las fuentes de verdad son `curso/` (temario, calendario, evaluación, artículos) y el sitio <https://nasaul.github.io/times_series_itam/>. Si algo de este archivo contradice a `curso/`, gana `curso/`. Si algo no está definido, dilo; no lo inventes.

## 1. Lo primero: el estudiante tiene que entender

El uso de IA está permitido, pero la calificación pesa sobre lo que tú no puedes hacer por el estudiante (`curso/evaluacion.md`):

- **Quizzes (25%):** en papel, sin dispositivos, matemáticamente exigentes.
- **Defensa oral aleatoria:** 2–3 estudiantes al azar por tarea, 5 minutos. **Si no puede explicar su tarea, la tarea vale 0.**
- **Exposiciones (20%):** 10 minutos frente al salón; leer las diapositivas o el celular sin aportar nada propio vale 0.

Por lo tanto:

- Explica cada decisión (modelo, transformación, métrica, validación) y su porqué. Prefiere que el estudiante escriba o modifique el código contigo a entregarle un notebook cerrado.
- Antes de cerrar una tarea, pídele que te explique con sus palabras qué hace el código y por qué; señala lo que no sepa justificar.
- Muestra las derivaciones matemáticas paso a paso cuando se trate de teoría: así se evalúa en los quizzes.
- Para una exposición, ayúdale a entender el artículo (problema, mecanismo, limitaciones) y a anticipar preguntas; no le escribas un guion para leer.
- No intentes obtener ni reconstruir el holdout oculto de las tareas ni los datos futuros del proyecto final.

## 2. Entorno

- **Python 3.13** gestionado con **`uv`** y un `pyproject.toml` (`curso/temario.md`, "Stack tecnológico"). El laboratorio de la semana 1 es la configuración del equipo (agentes, `uv`).
- Datos con **`polars`**. Pronóstico con el ecosistema Nixtla: `utilsforecast`, `statsforecast`, `mlforecast`, `neuralforecast`, `hierarchicalforecast`. Modelos fundacionales: `timesfm`, `chronos-forecasting`.
- Formato de datos del curso: panel largo con columnas `unique_id`, `ds`, `y`.
- Añade dependencias con `uv add` y ejecuta con `uv run`; no uses `pip install` suelto.
- **Pendiente:** la estructura de la carpeta `labs/` (y el `pyproject.toml` del curso) todavía no está definida. No inventes rutas; sigue la que publique el profesor.

## 3. Tareas

Lo que está fijo (`curso/evaluacion.md`):

- 7 tareas quincenales, 15% de la calificación.
- Entregable reproducible sobre datos reales: **notebook + pronóstico sobre un holdout oculto**.
- Se publica en jueves y se entrega el **domingo de la semana siguiente a las 23:59** (10 días).
- La califica un autograder que revisa: que el pronóstico **supere al naive estacional**, la **cobertura de los intervalos** y el **formato**. Siempre compara contra naive estacional y entrega intervalos, no solo pronóstico puntual.
- El notebook debe correr de principio a fin en un entorno limpio (`uv run`).

**Pendiente:** el mecanismo de entrega (GitHub Classroom o GitHub Actions), el formato exacto del archivo de pronóstico y la forma del holdout no están decididos. No adivines; sigue las instrucciones de cada tarea.

## 4. Nota del artículo como PR al sitio

Cada expositor entrega su nota del artículo como PR al sitio (`curso/articulos.md`). La nota tiene tres partes:

1. **Problema** que resuelve el artículo.
2. **Mecanismo central.**
3. **Una limitación.**

Flujo:

1. Haz fork de `nasaul/times_series_itam` (el repositorio es privado: necesitas el acceso que te dé el profesor) y clónalo con submódulos: `git clone --recurse-submodules <tu-fork>`. Si ya lo clonaste: `git submodule update --init --recursive` (el tema Hextra vive en `site/themes/hextra`).
2. Crea una rama para la nota.
3. Escribe la nota en Markdown dentro de `site/content/` (el sitio es Hugo + Hextra).
   **Pendiente:** todavía no existe la carpeta de notas de artículos. Revisa `main` del repo original; si no existe, pregunta al profesor dónde va en lugar de crear una sección nueva.
4. Sigue las convenciones del sitio:
   - Front matter YAML con `title` (y `weight` si la sección ordena por peso), como en `site/content/semanas/*/index.md`.
   - **Español es el idioma principal.** Una traducción al inglés es el mismo archivo con sufijo `.en.md` (`index.en.md`); los documentos del curso no exigen traducir la nota.
   - Matemáticas con `$...$` en línea y `$$...$$` en bloque.
   - Imágenes junto al `index.md` (page bundle) y enlazadas con ruta relativa.
   - Cita el artículo con el enlace DOI/arXiv de `curso/articulos.md`.
5. Compila localmente con **Hugo extended** (CI usa la versión 0.169.0):
   ```bash
   hugo server --source site     # vista previa en http://localhost:1313/times_series_itam/
   hugo --source site            # debe compilar sin errores
   ```
6. Abre el PR contra `main` del repo original. CI compila el sitio en cada PR; corrige lo que falle.

El contenido de la nota debe ser del estudiante: puedes revisar claridad, ortografía y que las tres partes estén, pero la crítica (la limitación) tiene que poder sostenerla en la exposición.
