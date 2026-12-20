# Tema 10. Entrevista de diseño de sistemas y cómo hablar como arquitecto

**Prioridad:** Crítico · **Tiempo:** 1 h

> En una entrevista de arquitectura no buscan la respuesta perfecta: buscan cómo piensas. Pregunta, estima, dibuja simple, profundiza donde duele y di en voz alta tus trade-offs.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. 1. Aclarar requisitos (5 min)"]
  P1["2. 2. Estimar (5 min)"]
  P2["3. 3. API y modelo de datos (5 min)"]
  P3["4. 4. Diseño de alto nivel (10 min)"]
  P4["5. 5. Profundizar (15 min)"]
  P5["6. 6. Cuellos de botella y fallos"]
  P6["7. 7. Resumir y trade-offs"]
  P7["8. Tus historias (STAR)"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **1. Aclarar requisitos (5 min).** Funcionales (qué hace) y no funcionales (usuarios, latencia, disponibilidad, consistencia). Acota: «me centro en publicar y leer, dejo fuera los pagos».
2. **2. Estimar (5 min).** Usuarios activos, peticiones/s, lectura vs escritura, almacenamiento en 5 años, ancho de banda. Números redondos, en voz alta.
3. **3. API y modelo de datos (5 min).** Endpoints principales (POST /urls, GET /{codigo}) y las entidades. Esto aterriza el problema.
4. **4. Diseño de alto nivel (10 min).** Cliente → CDN → balanceador → servicios → caché → BD → cola → workers. Cajas grandes, flujo de una petición de punta a punta.
5. **5. Profundizar (15 min).** En lo crítico de ESTE sistema: generar IDs únicos, el feed, la búsqueda, el particionado. El entrevistador suele guiarte; síguele.
6. **6. Cuellos de botella y fallos.** ¿Qué pasa si se cae la BD? ¿Y con 10 veces más tráfico? SPOFs, hot spots, caché, réplicas, colas, monitorización.
7. **7. Resumir y trade-offs.** Cierra en 1 minuto: qué has diseñado, qué decisiones tomaste, qué sacrificaste y qué harías con más tiempo.
8. **Tus historias (STAR).** Para las preguntas de experiencia: Situación, Tarea, Acción, Resultado. Con números: «reduje el coste un 30 %», «bajamos el p99 de 2 s a 300 ms».

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Conocer los 7 pasos del método<br>☐ Saber dibujar una arquitectura web básica<br>☐ Preparar 3 historias STAR |
| **Junior** | ☐ Diseñar un acortador de URLs completo<br>☐ Hacer estimaciones en voz alta sin bloquearte<br>☐ Usar la jerga con naturalidad (trade-off, SPOF, p99, idempotente) |
| **Senior** | ☐ Diseñar un feed, un chat o un sistema de reservas<br>☐ Defender decisiones con alternativas descartadas<br>☐ Liderar la conversación sin perder al entrevistador |
| **Experto** | ☐ Sistemas globales: multi-región, consistencia, coste<br>☐ Conectar decisiones técnicas con impacto de negocio<br>☐ Contar cómo influyes en equipos sin autoridad formal |

## Esquema: La pizarra de una entrevista: acortador de URLs

`Pizarra · 45 minutos`

```text
REQUISITOS: acortar URL, redirigir, caducidad · 99,9 % · p99 < 100 ms
NÚMEROS: 100 M URLs/mes ≈ 40 escrituras/s · lectura x100 ≈ 4 000/s
          5 años ≈ 6 000 M URLs x 500 B ≈ 3 TB
API: POST /urls {largo} -> {codigo} · GET /{codigo} -> 301

Cliente -> CDN -> ALB -> [API x N] -> [Redis caché] -> [BD clave-valor]
                                   \-> [Generador de IDs (base62)]

PROFUNDIZAR: IDs únicos sin colisiones · caché de las más usadas
TRADE-OFFS: 301 (cachea, menos analítica) vs 302 (más carga, más datos)
```

1. **Requisitos** (Requirements): Primero, y con números de calidad.
2. **Estimaciones** (Capacity estimation): Peticiones/s y almacenamiento en voz alta.
3. **API** (API design): Aterriza el problema en 2 endpoints.
4. **Diseño de alto nivel** (High-level design): El recorrido de una petición de punta a punta.
5. **Profundizar** (Deep dive): Las partes difíciles de ESTE sistema.
6. **Trade-offs** (Trade-offs): Decir qué ganas y qué pierdes con cada opción.

## Casos: ¿qué harías?

<details><summary><b>Te piden «diseña Twitter» y te quedas en blanco</b></summary>

1. Respira y pregunta requisitos
2. Acota: publicar tuit, timeline, seguir
3. Sigue los 7 pasos aunque sea en simple

**Clave:** Saltar al diseño sin método. El método te salva.

</details>

<details><summary><b>El entrevistador dice «¿y si hay 100 veces más tráfico?»</b></summary>

1. ¿Qué pieza se satura primero?
2. Caché, réplicas, sharding, colas, CDN
3. Di el trade-off de cada medida

**Clave:** Te está pidiendo cuellos de botella y escalado horizontal.

</details>

<details><summary><b>Te preguntan algo que no sabes</b></summary>

1. Decirlo con honestidad
2. Razonar en voz alta desde principios
3. Relacionarlo con algo que sí sabes

**Clave:** Inventar se nota; razonar puntúa.

</details>

<details><summary><b>«Háblame de una discusión técnica con otro equipo»</b></summary>

1. Historia STAR
2. Cómo usaste datos y trade-offs
3. Cómo quedó documentado (ADR) y la relación después

**Clave:** Buscan influencia y comunicación, no tener razón.

</details>

## Tus historias

- **Historia 1 · Infraestructura como código**  
  Situación: entornos creados a mano. Acción: lo pasé a Terraform con módulos, estado remoto y plan en cada PR. Resultado: entornos reproducibles en minutos (tu lab terraform-aws-app).
- **Historia 2 · Alta disponibilidad y coste**  
  Diseñé una VPC multi-AZ con ALB y autoescalado, presupuestos y alertas de coste. Decidí no usar NAT Gateway en el lab: trade-off entre coste y aislamiento.
- **Historia 3 · Desacoplar con colas**  
  Un proceso síncrono saturaba la API: lo moví a SQS + Lambda con DLQ y consumidores idempotentes. La API dejó de caer en los picos.
- **Historia 4 · Observabilidad**  
  Montamos métricas, logs y trazas con OpenTelemetry, Grafana y Jaeger: pasamos de «no sé qué falla» a encontrar la causa en minutos.
- **Historia 5 · Una decisión que salió mal**  
  Cuenta un error real, qué aprendiste y qué cambiaste (por ejemplo, empezar a escribir ADRs). Demuestra madurez.
- **Frase de cierre**  
  «Con más tiempo añadiría X; lo dejé fuera porque el requisito principal era Y». Muestra que priorizas.

## Trucos

- Habla mientras dibujas: el silencio largo puntúa como bloqueo.
- Escribe los requisitos y números en una esquina de la pizarra y vuelve a ellos.
- Nombra al menos 2 alternativas antes de elegir.
- Para «dar el pego»: usa la jerga solo cuando sepas explicarla con un ejemplo.
- Termina siempre con: qué sacrificaste y qué mejorarías.

## Práctica

- [ ] Diseña en 45 min con cronómetro: acortador de URLs, siguiendo los 7 pasos.
- [ ] Graba en el móvil tus 5 historias STAR, 2 minutos cada una.
- [ ] Explica a alguien (o a la cámara) el diagrama de tu lab sin mirar notas.

## Para ampliar

- <https://github.com/donnemartin/system-design-primer>
- <https://bytebytego.com/>

## Cuestionario

[Cuestionario del tema 10](../cuestionarios/tema-10.md)

**Siguiente:** [Tema 11. Travel tech: arquitectura de una cadena hotelera](tema-11.md)
