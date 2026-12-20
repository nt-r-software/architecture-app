# Tema 12. Live de HLD: diseño de alto nivel en directo

**Prioridad:** Crítico · **Tiempo:** 2 h

> Un HLD (High-Level Design) es el diseño de alto nivel de una solución: qué piezas hay, cómo se hablan, dónde viven los datos y cómo se cumplen los requisitos no funcionales. En una validación técnica «live» te dan un caso y lo diseñas en directo, en 45-60 minutos, pensando en voz alta.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. 1. Aclarar el problema (5 min)"]
  P1["2. 2. Requisitos no funcionales (5 min)"]
  P2["3. 3. Contexto: la caja negra (5 min)"]
  P3["4. 4. Contenedores y flujos (15 min)"]
  P4["5. 5. Datos e integraciones (5 min)"]
  P5["6. 6. Transversales (5 min)"]
  P6["7. 7. Riesgos, trade-offs y ADR (5 min)"]
  P7["8. 8. Cierre (2 min)"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **1. Aclarar el problema (5 min).** Preguntas antes de dibujar: quién lo usa, qué tiene que hacer, cuánto volumen, qué sistemas existen ya, qué restricciones (cloud, presupuesto, plazos, legal). Apuntas supuestos y lo que queda fuera de alcance.
2. **2. Requisitos no funcionales (5 min).** Disponibilidad, latencia, escala, seguridad, RGPD/PCI, coste, RTO/RPO. Con números: «99,9 %, p95 < 500 ms, picos x10 en campañas».
3. **3. Contexto: la caja negra (5 min).** Diagrama C4 de contexto: usuarios, tu sistema y los sistemas externos (PMS, CRS, channel manager, pasarela de pago, CRM).
4. **4. Contenedores y flujos (15 min).** Las piezas principales (front, API gateway, servicios, BD, caché, bus de eventos) y el recorrido de 1-2 casos de uso clave: qué es síncrono y qué asíncrono.
5. **5. Datos e integraciones (5 min).** Qué datos maneja cada pieza, quién es el dueño, qué BD y por qué; contratos con terceros (REST, eventos, XML/SOAP) e idempotencia.
6. **6. Transversales (5 min).** Seguridad (identidad, cifrado, secretos), observabilidad (logs, métricas, trazas), despliegue (cloud, multi-AZ, CI/CD), escalado y coste.
7. **7. Riesgos, trade-offs y ADR (5 min).** Qué decides, qué alternativa descartas y por qué; riesgos con su mitigación; qué harías en la fase 2.
8. **8. Cierre (2 min).** Resumen en 4 frases: problema, solución, decisiones clave, siguientes pasos. Preguntas al entrevistador.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Qué es un HLD y en qué se diferencia de un LLD<br>☐ Qué te van a pedir en un live<br>☐ Las partes de un documento HLD |
| **Junior** | ☐ Hacer preguntas aclaratorias y apuntar supuestos<br>☐ Dibujar contexto y contenedores de un caso<br>☐ Elegir síncrono o asíncrono con un motivo |
| **Senior** | ☐ Cubrir los no funcionales con números<br>☐ Explicar trade-offs y descartar alternativas<br>☐ Seguridad, observabilidad y despliegue sin que te lo pidan |
| **Experto** | ☐ Gestionar el tiempo y cambiar de rumbo si cambian los requisitos<br>☐ Plan de migración y fases (MVP → fase 2)<br>☐ Defender el diseño ante preguntas difíciles con calma |

## Esquema: La pizarra de un live de HLD: motor de reservas hotelero

`Pizarra · HLD en 45 minutos`

```text
REQ: buscar y reservar en web/app · 99,9 % · p95 < 500 ms · picos x10 · PCI · RGPD
SUPUESTOS: 2 M búsquedas/día, 2 000 reservas/día · fuera de alcance: fidelización

Huésped -> [CDN + WAF] -> [API Gateway] -> [Búsqueda] -> [Caché disponibilidad]
                                       \-> [Reservas] -> [BD inventario (SQL)]
                                                   \-> [Pagos] -> (Pasarela: token)
  [Reservas] --evento ReservaCreada--> [Bus] -> [CRS] -> [PMS hotel] / [CRM] / [Email]

TRANSVERSAL: OIDC · secretos en vault · logs+métricas+trazas · 2 AZ · CI/CD
RIESGOS: overbooking -> descuento atómico · PMS caído -> cola+reintentos
ADR: caché de búsqueda con TTL 60 s (gano escala, pierdo frescura)
```

1. **Requisitos con números** (Non-functional requirements): Lo primero, y medibles.
2. **Supuestos y alcance** (Assumptions & scope): Lo que das por bueno y lo que dejas fuera.
3. **Camino de lectura** (Read path): Búsquedas desde caché: look-to-book alto.
4. **Camino de escritura** (Write path): Reserva con consistencia fuerte y pago tokenizado.
5. **Integración asíncrona** (Event-driven integration): Eventos al CRS, PMS y CRM sin bloquear al huésped.
6. **Transversales** (Cross-cutting concerns): Seguridad, observabilidad y despliegue.
7. **Riesgos y decisiones** (Risks & ADR): Cada riesgo con su mitigación y cada decisión con su trade-off.

## Casos: ¿qué harías?

<details><summary><b>Te dan el caso y te quedas en blanco</b></summary>

1. Respira y empieza por preguntas: usuarios, volumen, sistemas existentes
2. Escribe los requisitos en la pizarra
3. Dibuja primero la caja del sistema y los externos

**Clave:** El método te saca del bloqueo: siempre puedes empezar por aclarar y por el contexto.

</details>

<details><summary><b>A mitad del live te cambian un requisito («ahora tiene que funcionar si cae una región»)</b></summary>

1. Repite el nuevo requisito en voz alta
2. Di qué piezas cambian (BD replicada, DNS con failover, activo-pasivo)
3. Explica el coste de ese cambio

**Clave:** Lo que evalúan es cómo adaptas el diseño, no que lo tuvieras previsto.

</details>

<details><summary><b>Te preguntan por una tecnología que no conoces</b></summary>

1. Dilo con naturalidad
2. Explica qué problema resolverías y con qué tipo de pieza
3. Compárala con algo que sí conoces

**Clave:** Razonar desde el problema vale más que nombrar productos.

</details>

<details><summary><b>Quedan 10 minutos y solo tienes cajas</b></summary>

1. Para y prioriza: no funcionales, seguridad y riesgos
2. Resume decisiones y trade-offs
3. Di qué harías después

**Clave:** Gestionar el tiempo también se evalúa: un diseño completo a alto nivel gana a uno perfecto a medias.

</details>

## Así suena un arquitecto

- **«Antes de dibujar, déjame aclarar un par de cosas»**  
  Abre así siempre: demuestra método y evita diseñar el problema equivocado.
- **«Voy a asumir que… ¿te parece bien?»**  
  Cuando falta un dato, haces un supuesto explícito y sigues.
- **«Esto lo dejo fuera de alcance para esta primera versión»**  
  Acotar es de arquitecto: no intentas resolverlo todo en 45 minutos.
- **«Aquí hay un trade-off: gano X pero pierdo Y»**  
  La frase más valorada en un live: no hay soluciones perfectas, hay decisiones.
- **«Esto lo dejaría en un ADR»**  
  Las decisiones importantes se documentan con contexto, alternativas y consecuencias.
- **«No lo he usado en producción, pero lo plantearía así…»**  
  Honestidad + razonamiento: mucho mejor que inventar.
- **«Si tuviera más tiempo, profundizaría en…»**  
  Cierre elegante: enseña que conoces los límites de tu diseño.

## Trucos

- HLD = qué piezas y cómo se hablan. LLD = clases, tablas y endpoints al detalle. En el live te piden HLD: no bajes a código.
- Orden de oro: preguntar → no funcionales → contexto → contenedores → datos → transversales → riesgos → cierre.
- Habla mientras dibujas: el entrevistador evalúa cómo piensas, no lo bonito que queda.
- Cada flecha con verbo y protocolo: «envía reserva (HTTPS)», «publica ARI (evento)».
- Pon números aunque sean aproximados: usuarios, peticiones por segundo, datos por año.
- Usa el sector: CRS, PMS, channel manager, ARI, overbooking. En RIU suma mucho.

## Práctica

- [ ] Simulacro 1 (45 min): HLD del motor de reservas de la web y la app de una cadena hotelera.
- [ ] Simulacro 2 (45 min): HLD del check-in online con app y llave digital.
- [ ] Simulacro 3 (45 min): HLD de la migración del CRS legado a la nube sin parar la venta.

## Para ampliar

- <https://c4model.com/>
- <https://github.com/donnemartin/system-design-primer>
- <https://arc42.org/overview>

## Cuestionario

[Cuestionario del tema 12](../cuestionarios/tema-12.md)

