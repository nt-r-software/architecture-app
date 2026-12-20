# Tema 2. Diagramas y esquemas: C4, UML y ADR

**Prioridad:** Crítico · **Tiempo:** 1 h

> Un diagrama es una conversación congelada: cada uno responde a UNA pregunta para UN público. C4 hace zoom como Google Maps: contexto → contenedores → componentes → código.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. C4 nivel 1: Contexto"]
  P1["2. C4 nivel 2: Contenedores"]
  P2["3. C4 nivel 3: Componentes"]
  P3["4. C4 nivel 4: Código"]
  P4["5. Diagrama de secuencia (UML)"]
  P5["6. Diagrama de despliegue / infraestructura"]
  P6["7. Modelo de datos (ER)"]
  P7["8. ADR y arc42"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **C4 nivel 1: Contexto.** Tu sistema como una sola caja, rodeada de personas y sistemas externos (pasarela de pago, correo). Para negocio: «¿qué es esto y con quién habla?».
2. **C4 nivel 2: Contenedores.** Las piezas que se despliegan: web SPA, API, base de datos, cola, worker. Cada flecha dice protocolo (HTTPS/JSON, SQL, AMQP). Es el diagrama más útil del día a día.
3. **C4 nivel 3: Componentes.** Zoom a un contenedor: sus módulos internos (controlador de pedidos, servicio de pagos, repositorio). Para los desarrolladores de ese servicio.
4. **C4 nivel 4: Código.** Clases y tablas. Casi nunca se dibuja a mano: lo genera el IDE. Solo para partes complicadas.
5. **Diagrama de secuencia (UML).** Quién llama a quién y en qué orden, con el tiempo hacia abajo. Ideal para explicar un flujo: login, pago, saga.
6. **Diagrama de despliegue / infraestructura.** Dónde corre cada cosa: VPC, subredes, zonas de disponibilidad, balanceador, clúster. Lo que dibujas con iconos de AWS.
7. **Modelo de datos (ER).** Entidades, atributos y relaciones (1:N, N:M). Se usa para hablar del esquema de la base de datos.
8. **ADR y arc42.** Los diagramas van acompañados de texto: ADRs para decisiones y arc42 como plantilla de documento de arquitectura completo (12 secciones).

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Nombrar los 4 niveles de C4<br>☐ Leer un diagrama de secuencia<br>☐ Saber qué es un ADR |
| **Junior** | ☐ Dibujar el diagrama de contexto y contenedores de un sistema que conoces<br>☐ Poner leyenda, protocolo en cada flecha y título<br>☐ Usar diagramas como código (Mermaid, PlantUML, Structurizr) |
| **Senior** | ☐ Elegir el diagrama según el público<br>☐ Mantener los diagramas junto al código (docs as code)<br>☐ Escribir un documento de arquitectura con arc42 |
| **Experto** | ☐ Un modelo, muchas vistas (Structurizr DSL)<br>☐ Vistas 4+1 de Kruchten y ArchiMate para arquitectura empresarial<br>☐ Diagramas que se validan contra el sistema real |

## Esquema: C4 nivel 1: diagrama de contexto

`Pizarra · Tienda online`

```text
   [Persona] Cliente            [Persona] Empleado
        |  compra productos          | gestiona catálogo
        v                            v
  +-------------------------------------------+
  |     TIENDA ONLINE  [Sistema de software]  |
  +-------------------------------------------+
        |  cobra [HTTPS]              | envía emails [SMTP]
        v                             v
  [Externo] Pasarela de pago     [Externo] Servicio de email
```

1. **Personas** (Person): Quién usa el sistema. Con un verbo que diga para qué.
2. **Tu sistema** (Software system): UNA sola caja. En este nivel no se ven las piezas de dentro.
3. **Sistemas externos** (External system): Lo que no es tuyo pero de lo que dependes. Suelen ir en gris.
4. **Flechas con verbo y protocolo** (Relationship): Qué hace la relación y por dónde: «cobra [HTTPS]».

## Esquema: C4 nivel 2: diagrama de contenedores

`Tienda online · Contenedores`

```text
  Cliente --HTTPS--> [Web SPA: React]
                          | JSON/HTTPS
                          v
                    [API Gateway: Kong]
                          |
              +-----------+-----------+
              v                       v
     [API Pedidos: Java]      [API Catálogo: Node]
         |  SQL      \ publica           | SQL
         v            \ [AMQP]         v
   (BD Pedidos:       [Cola: SQS]   (BD Catálogo:
    PostgreSQL)            |         MongoDB)
                           v
                  [Worker Facturación]   - - -> asíncrono
```

1. **Frontend** (Single-page app): Lo que corre en el navegador del usuario.
2. **Puerta de entrada** (API Gateway): Autentica, limita y enruta hacia cada servicio.
3. **Servicios con su tecnología** (Containers): Cada caja dice qué es y en qué está hecha.
4. **Base de datos por servicio** (Database per service): Pedidos no lee la BD de Catálogo: cada uno la suya.
5. **Comunicación asíncrona** (Message queue): Pedidos publica y Facturación procesa a su ritmo.

## Esquema: Diagrama de secuencia: un pago con reintento

`secuencia-pago.mmd (Mermaid)`

```text
sequenceDiagram
  participant C as Cliente
  participant P as API Pedidos
  participant G as Pasarela pago
  C->>P: POST /pedidos (Idempotency-Key: abc)
  P->>G: cobrar 49,90 €
  G--xP: timeout (2 s)
  P->>G: reintento con backoff (misma clave)
  G-->>P: 200 cobrado
  P-->>C: 201 Created
  Note over P,G: la clave evita cobrar dos veces
```

1. **Participantes** (Participants): Columnas: cada uno una línea de vida.
2. **Mensajes en orden** (Messages): El tiempo va hacia abajo.
3. **El caso de error** (Failure path): Lo interesante de una secuencia: qué pasa cuando falla.
4. **Respuestas** (Replies): Flecha discontinua = respuesta.
5. **Nota** (Note): Aclaraciones sobre el diagrama, como la idempotencia.

## Casos: ¿qué harías?

<details><summary><b>Tu diagrama tiene 40 cajas y nadie lo entiende</b></summary>

1. ¿Para quién es?
2. Partirlo en niveles C4: contexto y contenedores
3. Quitar lo que no responde a la pregunta del diagrama

**Clave:** Mezclar niveles de abstracción en un mismo diagrama.

</details>

<details><summary><b>Te piden explicar cómo funciona el login con SSO</b></summary>

1. Diagrama de secuencia
2. Actores: navegador, app, proveedor de identidad (IdP)
3. Pasos: redirección, login, código, token

**Clave:** Los flujos en el tiempo se cuentan con secuencia, no con cajas.

</details>

<details><summary><b>Los diagramas de Confluence están desactualizados</b></summary>

1. Pasarlos a diagramas como código en el repo
2. Revisarlos en las PR
3. Generar lo que se pueda (infra, modelo de datos)

**Clave:** Documentación separada del código = documentación muerta.

</details>

## Así suena un arquitecto

- **«Bájame al nivel de contenedores»**  
  Pide el diagrama C4 nivel 2: qué se despliega y cómo se habla.
- **«¿Esa flecha es síncrona o asíncrona?»**  
  Pregunta clave en cualquier diagrama: cambia la disponibilidad y la latencia.
- **«Este diagrama no tiene leyenda»**  
  Crítica clásica: sin leyenda nadie sabe qué significa un color o una línea discontinua.
- **«Hagamos un diagrama de secuencia del happy path y luego del caso de error»**  
  El camino feliz y qué pasa cuando algo falla (timeouts, reintentos).
- **«Diagrams as code»**  
  Diagramas escritos en texto (Mermaid, PlantUML) y versionados en git, como el resto del código.
- **«¿Dónde está el boundary del sistema?»**  
  El límite: qué es tuyo y qué es externo. En C4 es la caja que agrupa los contenedores.

## Trucos

- C4 = Contexto, Contenedores, Componentes, Código. Como hacer zoom en Google Maps.
- Cada flecha con verbo y protocolo: «Envía pedidos [HTTPS/JSON]».
- Un diagrama, una pregunta, un público.
- Contenedor en C4 NO es contenedor Docker: es cualquier cosa desplegable (app, BD, función).
- En la entrevista, dibuja primero cajas grandes; detalla solo donde te pregunten.

## Práctica

- [ ] Dibuja en Mermaid el C4 de contexto y contenedores de tu lab (tienda, Kong, Kubernetes, observabilidad).
- [ ] Diagrama de secuencia de un pedido: usuario → Kong → API → cola → worker → BD.
- [ ] Escribe 3 ADRs para tu lab en docs/adr/0001-…md con la plantilla de Michael Nygard.

## Para ampliar

- <https://c4model.com/>
- <https://arc42.org/>
- <https://mermaid.js.org/>

## Cuestionario

[Cuestionario del tema 2](../cuestionarios/tema-02.md)

**Siguiente:** [Tema 3. Principios de diseño: SOLID, DDD y hexagonal](tema-03.md)
