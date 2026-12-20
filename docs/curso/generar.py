"""Genera el curso en Markdown y la página interactiva a partir del contenido en Python.

    python3 docs/curso/generar.py

Edita temas.py, glosario.py, preguntas.py, pantallas.py o siglas.json y vuelve a ejecutar:
así curso, cuestionarios, exámenes y app nunca se desincronizan.
"""
import json
import random
import sys
from pathlib import Path

AQUI = Path(__file__).parent
DOCS = AQUI.parent
sys.path.insert(0, str(AQUI))
from temas import TEMAS as temas  # noqa: E402
from preguntas import PREGUNTAS as preguntas  # noqa: E402
from glosario import GLOSARIO as glosario  # noqa: E402
from glosario_preguntas import preguntas_glosario  # noqa: E402
from pantallas import PANTALLAS  # noqa: E402
LETRAS = "ABCD"


def barajar(p, rnd):
    orden = [0, 1, 2, 3]
    rnd.shuffle(orden)
    return orden, LETRAS[orden.index(0)]


def mermaid(flujo):
    nodos = [f'  P{i}["{i + 1}. {f["t"]}"]' for i, f in enumerate(flujo)]
    flechas = [f"  P{i} --> P{i + 1}" for i in range(len(flujo) - 1)]
    return "```mermaid\nflowchart LR\n" + "\n".join(nodos + flechas) + "\n```"


def tema_md(t):
    sig = next((x for x in temas if x["n"] == t["n"] + 1), None)
    out = [f"# Tema {t['n']}. {t['titulo']}", "",
           f"**Prioridad:** {t['peso']} · **Tiempo:** {t['tiempo']}", "",
           f"> {t['frase']}", "", "## Cómo funciona", "", mermaid(t["flujo"]), ""]
    out += [f"{i + 1}. **{f['t']}.** {f['d']}" for i, f in enumerate(t["flujo"])]
    out += ["", "## De cero a experto", "", "| Nivel | Qué tienes que dominar |", "|---|---|"]
    out += [f"| **{n['n']}** | " + "<br>".join(f"☐ {p}" for p in n["p"]) + " |" for n in t["niveles"]]
    for p in [x for x in PANTALLAS if x["t"] == t["n"]]:
        out += ["", f"## Esquema: {p['titulo']}", "", f"`{p['nombre']}`", "", "```text"] + p["lineas"] + ["```", ""]
        out += [f"{m['n']}. **{m['es']}** ({m['en']}): {m['d']}" for m in p["marcas"]]
    out += ["", "## Casos: ¿qué harías?", ""]
    for s in t["sipasa"]:
        out += [f"<details><summary><b>{s['s']}</b></summary>", ""]
        out += [f"{i + 1}. {m}" for i, m in enumerate(s["m"])]
        out += ["", f"**Clave:** {s['c']}", "", "</details>", ""]
    out += ["## " + ("Tus historias" if t["n"] == 10 else "Así suena un arquitecto"), ""]
    out += [f"- **{c['c']}**  \n  {c['q']}" for c in t["comandos"]]
    out += ["", "## Trucos", ""] + [f"- {x}" for x in t["trucos"]]
    out += ["", "## Práctica", ""] + [f"- [ ] {x}" for x in t["practica"]]
    out += ["", "## Para ampliar", ""] + [f"- <{u}>" for u in t["urls"]]
    out += ["", "## Cuestionario", "", f"[Cuestionario del tema {t['n']}](../cuestionarios/tema-{t['n']:02d}.md)", ""]
    if sig:
        out += [f"**Siguiente:** [Tema {sig['n']}. {sig['titulo']}](tema-{sig['n']:02d}.md)"]
    return "\n".join(out) + "\n"


def cuestionario_md(titulo, lista, semilla, nota=""):
    rnd = random.Random(semilla)
    out = [f"# {titulo}", ""]
    if nota:
        out += [nota, ""]
    sol = []
    for i, p in enumerate(lista, 1):
        orden, letra = barajar(p, rnd)
        out += [f"**{i}. {p['q']}**", ""]
        out += [f"- {LETRAS[k]}) {p['o'][o]}" for k, o in enumerate(orden)]
        out += [""]
        sol.append(f"{i}. **{letra}**. {p['e']}")
    out += ["<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>", ""] + sol + ["", "</details>", ""]
    return "\n".join(out)


(DOCS / "cuestionarios").mkdir(exist_ok=True)
(DOCS / "examenes").mkdir(exist_ok=True)

for t in temas:
    (AQUI / f"tema-{t['n']:02d}.md").write_text(tema_md(t), encoding="utf-8")
    lista = [p for p in preguntas if p["t"] == t["n"]]
    (DOCS / "cuestionarios" / f"tema-{t['n']:02d}.md").write_text(
        cuestionario_md(f"Cuestionario · Tema {t['n']}. {t['titulo']}", lista, t["n"]), encoding="utf-8")

for e in range(1, 6):
    rnd = random.Random(1000 + e)
    lista = rnd.sample(preguntas, 30)
    (DOCS / "examenes" / f"examen-{e}.md").write_text(cuestionario_md(
        f"Examen tipo carnet nº {e}", lista, 2000 + e,
        "30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** "
        "Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez."), encoding="utf-8")

indice = ["# Arquitectura de software exprés", "",
          "Abre **[index.html](index.html)** en el navegador para la versión interactiva (modo juego para el móvil: tarjetas que se deslizan, esquemas señalados, puntos, rachas, examen carnet con 3 vidas y reto Rayo de 60 s).", "",
          "| Tema | Prioridad | Tiempo | Cuestionario |", "|---|---|---|---|",
          f"| [0. Glosario: la jerga del arquitecto](tema-00-glosario.md) | Empieza aquí | {len(glosario)} palabras | en la versión interactiva |"]
indice += [f"| [{t['n']}. {t['titulo']}](tema-{t['n']:02d}.md) | {t['peso']} | {t['tiempo']} | [preguntas](../cuestionarios/tema-{t['n']:02d}.md) |" for t in temas]
indice += ["", "**Exámenes tipo carnet** (30 preguntas, máximo 3 fallos): " + " · ".join(f"[nº {e}](../examenes/examen-{e}.md)" for e in range(1, 6)), ""]
(AQUI / "README.md").write_text("\n".join(indice), encoding="utf-8")

gl = ["# Tema 0. Glosario: la jerga del arquitecto", "", "Cada palabra en una línea y con un ejemplo. Parte 1 = lo básico; parte 2 = lo avanzado.", ""]
for parte in (1, 2):
    gl += [f"## Parte {parte}: {'lo básico' if parte == 1 else 'lo avanzado'}", ""]
    for cat in dict.fromkeys(g["cat"] for g in glosario):
        filas = [g for g in glosario if g["parte"] == parte and g["cat"] == cat]
        if filas:
            gl += [f"### {cat}", "", "| Palabra | Qué es | Ejemplo |", "|---|---|---|"]
            gl += [f"| **{g['t']}** | {g['d']} | {g['ej']} |" for g in filas] + [""]
(AQUI / "tema-00-glosario.md").write_text("\n".join(gl), encoding="utf-8")

pl = (AQUI / "plantilla.html").read_text(encoding="utf-8")
j = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")  # noqa: E731
html = (pl.replace("__TEMAS__", j(temas))
        .replace("__PREGUNTAS__", j(preguntas + preguntas_glosario(glosario)))
        .replace("__GLOSARIO__", j(glosario))
        .replace("/*__PANTALLAS__*/", "const PANTALLAS = " + j(PANTALLAS) + ";\n"
                 + (AQUI / "pantallas.js").read_text(encoding="utf-8"))
        .replace("/*__SIGLAS__*/", "const SIGLAS = " + (AQUI / "siglas.json").read_text(encoding="utf-8").strip() + ";\n"
                 + (AQUI / "siglas.js").read_text(encoding="utf-8")))
(AQUI / "index.html").write_text(html, encoding="utf-8")
print(f"{len(temas)} temas, {len(glosario)} palabras de glosario, {len(preguntas)} preguntas, "
      f"{len(PANTALLAS)} esquemas, 5 exámenes generados")
