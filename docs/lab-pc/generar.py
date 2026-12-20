"""Genera docs/lab-pc/datos.js (lo que lee index.html) a partir de:

- docs/curso/temas.py, preguntas.py, glosario.py, pantallas.py y siglas.json (mismo contenido que el curso del móvil)
- docs/lab-pc/contenido/tNN.py (lecciones por nivel, ejercicios, retos escritos, casos y preguntas extra del PC)

    python3 docs/lab-pc/generar.py

Los ids de las preguntas del móvil se conservan (su posición en la lista), así el JSON de progreso
del móvil se puede importar en el PC. Las preguntas nuevas usan ids "x<tema>-<n>".
"""
import copy
import json
import sys
from pathlib import Path

AQUI = Path(__file__).parent
CURSO = AQUI.parent / "curso"
sys.path.insert(0, str(CURSO))
from temas import TEMAS  # noqa: E402
from preguntas import PREGUNTAS  # noqa: E402
from glosario import GLOSARIO as glosario  # noqa: E402
from glosario_preguntas import preguntas_glosario  # noqa: E402
from pantallas import PANTALLAS  # noqa: E402


def L(nivel, t, d, code="", ojo=""):
    return {"nv": nivel, "t": t, "d": d, "code": code, "ojo": ojo}


def LAB(id, t, obj, minutos, pasos):
    return {"id": id, "t": t, "obj": obj, "min": minutos, "pasos": pasos}


def P(t, code="", ok=""):
    return {"t": t, "code": code, "ok": ok}


def R(q, a, sol, pista=""):
    return {"q": q, "a": a, "sol": sol, "pista": pista}


def A(s, o, ok, e):
    return {"s": s, "o": o, "ok": ok, "e": e}


def Q(q, o, e):
    return {"q": q, "o": o, "e": e}


temas = copy.deepcopy(TEMAS)
preguntas = copy.deepcopy(PREGUNTAS)
for i, p in enumerate(preguntas):
    p["id"] = str(i)

total = {"lecciones": 0, "labs": 0, "retos": 0, "averias": 0, "preguntas": 0}
for t in temas:
    ns = {"L": L, "LAB": LAB, "P": P, "R": R, "A": A, "Q": Q}
    exec((AQUI / "contenido" / f"t{t['n']:02d}.py").read_text(encoding="utf-8"), ns)
    extra = ns["T"]
    for k in ("lecciones", "labs", "retos", "averias"):
        t[k] = extra[k]
        total[k] += len(extra[k])
    for i, r in enumerate(t["retos"]):
        r["id"] = f"r{t['n']}-{i}"
    for i, a in enumerate(t["averias"]):
        a["id"] = f"a{t['n']}-{i}"
    for i, l in enumerate(t["lecciones"]):
        l["id"] = f"l{t['n']}-{i}"
    for i, q in enumerate(extra["preguntas"]):
        assert len(q["o"]) == 4, q["q"]
        preguntas.append({"t": t["n"], "id": f"x{t['n']}-{i}", **q})
        total["preguntas"] += 1

preguntas += preguntas_glosario(glosario)
j = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")  # noqa: E731
js = ("// Generado por generar.py: no editar a mano.\n"
      f"const TEMAS = {j(temas)};\n"
      f"const PREGUNTAS = {j(preguntas)};\n"
      f"const GLOSARIO = {j(glosario)};\n"
      f"const SIGLAS = {(CURSO / 'siglas.json').read_text(encoding='utf-8').strip()};\n"
      + (CURSO / "siglas.js").read_text(encoding="utf-8")
      + f"const PANTALLAS = {j(PANTALLAS)};\n"
      + (CURSO / "pantallas.js").read_text(encoding="utf-8"))
(AQUI / "datos.js").write_text(js, encoding="utf-8")
print(f"{len(temas)} temas, {len(glosario)} palabras de glosario, {len(preguntas)} preguntas en total; nuevo contenido: {total}")
