"""Genera preguntas tipo test a partir de glosario.json (las usan el curso del móvil y el lab de PC).

Cada palabra da una pregunta con id "g-<id>" y tema 0. Siempre salen iguales (semilla fija),
así el progreso guardado sigue apuntando a las mismas preguntas.
"""
import random


def preguntas_glosario(glos):
    out = []
    for i, g in enumerate(glos):
        rnd = random.Random("glosario-" + g["id"])
        misma = [x for x in glos if x["cat"] == g["cat"] and x["id"] != g["id"]]
        otras = [x for x in glos if x["id"] != g["id"] and x not in misma]
        dis = rnd.sample(misma, min(3, len(misma)))
        if len(dis) < 3:
            dis += rnd.sample(otras, 3 - len(dis))
        nombre = g["t"].split(" (")[0].split(" / ")[0].lower()
        delata = nombre.split()[0] in g["d"].lower()
        if i % 2 == 0 or delata:
            q = {"q": f"¿Qué significa «{g['t']}»?", "o": [g["d"]] + [x["d"] for x in dis]}
        else:
            q = {"q": f"¿Cómo se llama esto? «{g['d']}»", "o": [g["t"]] + [x["t"] for x in dis]}
        out.append({"t": 0, "p": g["parte"], "id": "g-" + g["id"], **q, "e": "Ejemplo: " + g["ej"]})
    return out
