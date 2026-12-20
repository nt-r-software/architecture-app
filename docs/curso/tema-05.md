# Tema 5. Integración: APIs, mensajería y sagas

**Prioridad:** Crítico · **Tiempo:** 1 h 30

> Los servicios se hablan de dos formas: preguntando y esperando (síncrono: REST, gRPC) o dejando un mensaje y siguiendo (asíncrono: colas, eventos). Elegir bien es elegir cómo falla tu sistema.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. REST"]
  P1["2. gRPC y GraphQL"]
  P2["3. Mensajería: colas"]
  P3["4. Pub/Sub y streaming"]
  P4["5. API Gateway"]
  P5["6. Fiabilidad de mensajes"]
  P6["7. Transacciones distribuidas: Saga"]
  P7["8. Outbox y contratos"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **REST.** Recursos con URLs y verbos HTTP (GET, POST, PUT, PATCH, DELETE), códigos de estado y JSON. El estándar de las APIs públicas. Se describe con OpenAPI.
2. **gRPC y GraphQL.** gRPC: binario (Protobuf) sobre HTTP/2, muy rápido, ideal entre servicios internos. GraphQL: el cliente pide exactamente los campos que quiere; ideal para frontends variados.
3. **Mensajería: colas.** Punto a punto: un productor deja mensajes y UN consumidor los procesa (SQS, RabbitMQ). Absorbe picos y desacopla en el tiempo.
4. **Pub/Sub y streaming.** Un evento llega a muchos suscriptores (SNS, EventBridge). Kafka guarda los eventos en un log ordenado y se pueden releer.
5. **API Gateway.** Puerta de entrada única: autenticación, rate limiting, enrutado, versionado. Kong o Amazon API Gateway. Puede incluir BFF (Backend for Frontend).
6. **Fiabilidad de mensajes.** Las entregas son «al menos una vez»: un mensaje puede llegar dos veces. Por eso los consumidores deben ser idempotentes. Lo que falla mucho va a una DLQ.
7. **Transacciones distribuidas: Saga.** No hay transacción entre servicios. Una saga es una serie de pasos locales; si uno falla, se ejecutan compensaciones (reembolsar, liberar stock).
8. **Outbox y contratos.** Outbox: guardas el cambio y el evento en la misma transacción y otro proceso lo publica; así no se pierden eventos. Los contratos se versionan y se prueban (contract testing).

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Verbos HTTP y códigos 200, 201, 400, 401, 403, 404, 500<br>☐ Diferencia entre síncrono y asíncrono<br>☐ Qué es una cola |
| **Junior** | ☐ Diseñar una API REST con buenos nombres y paginación<br>☐ Idempotencia y DLQ<br>☐ Cuándo REST, gRPC o GraphQL |
| **Senior** | ☐ Sagas (coreografía y orquestación) y compensaciones<br>☐ Patrón outbox<br>☐ Versionado de APIs y compatibilidad hacia atrás |
| **Experto** | ☐ Diseño de eventos y esquemas (Schema Registry, AsyncAPI)<br>☐ Exactly-once en la práctica: idempotencia + deduplicación<br>☐ Gobierno de APIs en una empresa (API-first, catálogo) |

## Esquema: Un contrato de API: OpenAPI

`openapi.yaml`

```text
openapi: 3.1.0
info: {title: API Pedidos, version: 2.0.0}
paths:
  /pedidos:
    post:
      parameters:
        - {name: Idempotency-Key, in: header, required: true}
      requestBody: {$ref: '#/components/schemas/NuevoPedido'}
      responses:
        '201': {description: Pedido creado}
        '400': {description: Datos no válidos}
        '409': {description: Clave repetida con otro contenido}
  /pedidos/{id}:
    get:
      responses: {'200': {}, '404': {}}
```

1. **Versión del contrato** (API version): Semver: un breaking change sube la versión mayor.
2. **Recurso y verbo** (Path + method): Sustantivos en plural y verbos HTTP.
3. **Idempotencia** (Idempotency key): El cliente manda una clave única para poder reintentar sin duplicar.
4. **Cuerpo con esquema** (Request schema): El formato se define una vez y se reutiliza.
5. **Códigos de respuesta** (Status codes): 201 creado, 400 error del cliente, 404 no existe, 409 conflicto.

## Casos: ¿qué harías?

<details><summary><b>Los clientes se quejan de cobros duplicados</b></summary>

1. ¿Hay reintentos en el cliente o el gateway?
2. ¿El endpoint de pago es idempotente? (Idempotency-Key)
3. ¿El consumidor de la cola deduplica?

**Clave:** Reintentos sin idempotencia.

</details>

<details><summary><b>En Black Friday el servicio de emails tumba el checkout</b></summary>

1. ¿El checkout llama al email de forma síncrona?
2. Mover el envío a una cola
3. Timeouts y circuit breaker

**Clave:** Dependencia síncrona innecesaria: lo no crítico, asíncrono.

</details>

<details><summary><b>Un mensaje hace fallar al consumidor una y otra vez</b></summary>

1. Mensaje veneno (poison message)
2. Máximo de reintentos y DLQ
3. Alarma sobre la DLQ

**Clave:** Falta de DLQ: un mensaje malo bloquea la cola.

</details>

<details><summary><b>Guardas el pedido pero a veces el evento PedidoCreado no sale</b></summary>

1. ¿Guardas y publicas en dos pasos separados?
2. Patrón outbox
3. CDC (Debezium) sobre la tabla outbox

**Clave:** Problema de doble escritura (dual write).

</details>

## Así suena un arquitecto

- **«Ese endpoint tiene que ser idempotente»**  
  Llamarlo 2 veces da el mismo resultado que 1. Clave con reintentos: usar Idempotency-Key.
- **«Desacoplémoslo con una cola»**  
  El que envía no espera; el que procesa va a su ritmo. Absorbe picos.
- **«At-least-once delivery»**  
  El mensaje llegará al menos una vez (quizá dos). Diseña para duplicados.
- **«¿Cuál es la compensación si falla el pago?»**  
  En una saga, la acción que deshace los pasos anteriores.
- **«API-first / contract-first»**  
  Primero se diseña y acuerda el contrato (OpenAPI), luego se programa.
- **«Breaking change»**  
  Un cambio que rompe a los clientes actuales (quitar un campo). Requiere nueva versión.

## Trucos

- Síncrono = acoplamiento en el tiempo: si el otro está caído, tú también.
- POST no es idempotente; PUT y DELETE sí (deberían).
- Kafka no es una cola: es un log. Los mensajes no se borran al leerlos.
- Toda cola necesita su DLQ y toda DLQ su alarma.
- 401 = no sé quién eres; 403 = sé quién eres y no puedes.

## Práctica

- [ ] Diseña la API REST de pedidos: rutas, verbos, códigos de respuesta, paginación. Escríbela en OpenAPI.
- [ ] En el lab (terraform/localstack) mira el módulo cola_con_dlq: ¿cuántos reintentos antes de la DLQ?
- [ ] Dibuja una saga de pedido: reservar stock → cobrar → enviar, con sus compensaciones.

## Para ampliar

- <https://microservices.io/patterns/data/saga.html>
- <https://www.asyncapi.com/>
- <https://spec.openapis.org/oas/latest.html>

## Cuestionario

[Cuestionario del tema 5](../cuestionarios/tema-05.md)

**Siguiente:** [Tema 6. Datos: SQL, NoSQL, CAP y cachés](tema-06.md)
