# Arquitectura de software exprés

Curso en formato juego (para el móvil) para aprender **arquitectura de software** y su jerga, de cero a experto:
glosario de 251 palabras, 12 temas, esquemas señalados (C4, secuencia, hexagonal, OpenAPI, DynamoDB, multi-AZ, STRIDE…),
136 preguntas + 1 por palabra, examen tipo carnet (30 preguntas, 3 vidas) y reto Rayo de 60 s.
Mismo motor que el curso de [terraform-aws-app](https://github.com/nt-r-software/terraform-aws-app).

**Empieza aquí:**

- **Móvil:** abre [`docs/curso/index.html`](docs/curso/index.html) en el navegador o lee [`docs/curso/README.md`](docs/curso/README.md).
- **PC:** abre [`docs/lab-pc/index.html`](docs/lab-pc/index.html). Es la versión de escritorio con más contenido: 140 lecciones por nivel, 25 ejercicios de diseño guiados (C4, ADR, OpenAPI, SQL, sagas, simulacros de HLD…), 61 retos de respuesta escrita, 38 casos «¿qué harías?», Lumi (tutora con voz) y música para concentrarte.

| Tema | Qué aprendes |
|---|---|
| 0. Glosario | La jerga: trade-off, SPOF, bounded context, idempotencia, p99, blast radius… |
| 1. Qué hace un arquitecto | Requisitos funcionales y no funcionales, trade-offs, ADR, ley de Conway |
| 2. Diagramas y esquemas | C4 (contexto, contenedores, componentes, código), UML de secuencia, despliegue, ER, arc42 |
| 3. Principios de diseño | Acoplamiento y cohesión, SOLID, KISS/DRY/YAGNI, hexagonal, clean, DDD |
| 4. Estilos arquitectónicos | Monolito modular, microservicios, SOA, event-driven, serverless, CQRS, event sourcing, strangler fig |
| 5. Integración | REST, gRPC, GraphQL, colas, pub/sub, Kafka, API gateway, idempotencia, DLQ, sagas, outbox |
| 6. Datos | SQL vs NoSQL, ACID/BASE, CAP/PACELC, réplicas, sharding, cachés, OLTP/OLAP, CDC |
| 7. Escala y resiliencia | Horizontal vs vertical, p99, circuit breaker, backoff + jitter, bulkhead, multi-AZ, RTO/RPO |
| 8. Cloud | AWS Well-Architected (6 pilares), landing zone, 7 R de migración, FinOps |
| 9. Seguridad y evolución | Zero Trust, OAuth/OIDC/JWT, STRIDE, observabilidad, fitness functions, deuda técnica |
| 10. Entrevista | Método de diseño de sistemas en 7 pasos, estimaciones, historias STAR |
| 11. Travel tech | Arquitectura de una cadena hotelera: PMS, CRS, motor de reservas, channel manager, GDS, OTAs, ARI, overbooking, look-to-book, PCI |
| 12. Live de HLD | Diseño de alto nivel en directo: método en 8 pasos y 45 minutos, preguntas aclaratorias, no funcionales, trade-offs y 3 simulacros |

## Editar el contenido

Todo sale de archivos Python fáciles de editar en `docs/curso/`:

| Archivo | Qué contiene |
|---|---|
| `temas.py` | Los 12 temas: cómo funciona, niveles, jerga, casos, trucos, práctica |
| `glosario.py` | Las palabras: una línea `G(...)` por palabra |
| `preguntas.py` | Preguntas tipo test (la primera opción es la correcta) |
| `pantallas.py` | Esquemas señalados (diagramas en texto con números) |
| `siglas.json` | Siglas que se explican solas debajo del texto |
| `plantilla.html` | La app (diseño y lógica del juego) |

Después de editar, regenera la app, los temas en Markdown, los cuestionarios y los 5 exámenes:

```bash
python3 docs/curso/generar.py
```

La versión PC añade su propio contenido en `docs/lab-pc/contenido/tNN.py` (lecciones, ejercicios, retos, casos y preguntas) y reutiliza el glosario y los temas del curso móvil. Para regenerarla:

```bash
python3 docs/lab-pc/generar.py
```

El progreso se guarda en el navegador y se puede exportar/importar como JSON o código desde el mapa.
