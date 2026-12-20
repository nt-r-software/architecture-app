# Tema 1. Qué hace un arquitecto de software

**Prioridad:** Base · **Tiempo:** 30 min

> Un arquitecto no elige la tecnología de moda: entiende el problema, decide qué atributos de calidad importan y explica qué sacrifica a cambio (trade-offs).

## Cómo funciona

```mermaid
flowchart LR
  P0["1. Entender el negocio"]
  P1["2. Requisitos funcionales"]
  P2["3. Requisitos no funcionales"]
  P3["4. Restricciones"]
  P4["5. Opciones y trade-offs"]
  P5["6. Decidir y documentar"]
  P6["7. Comunicar"]
  P7["8. Acompañar y evolucionar"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **Entender el negocio.** Antes de dibujar cajas: ¿quién usa el sistema, qué gana la empresa, qué pasa si se cae? Se habla con producto, negocio y usuarios (stakeholders).
2. **Requisitos funcionales.** Lo que el sistema HACE: «el cliente puede pagar con tarjeta», «el admin descarga un informe». Suelen venir en historias de usuario.
3. **Requisitos no funcionales.** CÓMO de bien lo hace: rendimiento, disponibilidad, seguridad, coste, mantenibilidad. Son los que más mueven la arquitectura. También se llaman atributos de calidad o «-ilities».
4. **Restricciones.** Lo que no se negocia: presupuesto, plazo, equipo que hay, normativa (RGPD, PCI), «todo debe ir en AWS».
5. **Opciones y trade-offs.** Se comparan 2 o 3 alternativas. Ninguna es perfecta: microservicios dan escalado independiente pero más complejidad operativa. Se elige sabiendo qué se pierde.
6. **Decidir y documentar.** La decisión se escribe en un ADR (Architecture Decision Record): contexto, decisión, consecuencias. Así dentro de un año alguien sabe POR QUÉ.
7. **Comunicar.** Diagramas (C4), presentaciones y conversaciones adaptadas a cada público: el CTO quiere coste y riesgo; los devs quieren contratos y límites.
8. **Acompañar y evolucionar.** La arquitectura no se entrega y se olvida: revisas código, resuelves dudas, mides y ajustas. Arquitectura evolutiva.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Distinguir requisito funcional y no funcional<br>☐ Explicar qué es un trade-off con un ejemplo<br>☐ Saber qué tipos de arquitecto existen |
| **Junior** | ☐ Listar los atributos de calidad típicos<br>☐ Leer un ADR y un diagrama C4<br>☐ Hacer preguntas de requisitos antes de diseñar |
| **Senior** | ☐ Escribir ADRs con alternativas descartadas<br>☐ Convertir «tiene que ir rápido» en un número medible (p99 < 300 ms)<br>☐ Hablar con negocio en términos de coste y riesgo |
| **Experto** | ☐ Definir principios de arquitectura para varios equipos<br>☐ Gobernanza ligera: guardarraíles en vez de aprobaciones<br>☐ Alinear arquitectura y organización (ley de Conway) |

## Esquema: Un ADR de verdad: así se documenta una decisión

`docs/adr/0003-base-de-datos.md`

```text
# ADR-0003: PostgreSQL como base de datos de pedidos
Estado: Aceptado · Fecha: 2026-11-04

## Contexto
Pedidos necesita transacciones (pedido + líneas + stock).
Volumen: 50 pedidos/s en pico. Equipo con experiencia SQL.

## Decisión
Usaremos PostgreSQL gestionado (Aurora) multi-AZ.

## Alternativas descartadas
- DynamoDB: escala más, pero sin JOINs ni transacciones cómodas
- MongoDB: el equipo no lo conoce

## Consecuencias
+ Transacciones ACID y SQL conocido
- Escalar escrituras más allá de 1 nodo exigirá sharding
```

1. **Título y número** (Title): Un ADR por decisión, numerados y sin borrar nunca: si cambia, se escribe otro que lo sustituye.
2. **Estado** (Status): Propuesto, Aceptado, Rechazado o Sustituido por ADR-00X.
3. **Contexto** (Context): Los hechos y requisitos que obligan a decidir. Con números.
4. **Decisión** (Decision): Qué se hace, en una o dos frases claras.
5. **Alternativas** (Considered options): Lo que se descartó y por qué. Es lo que más valor tiene dentro de un año.
6. **Consecuencias** (Consequences): Lo bueno y lo malo que aceptas: el trade-off escrito.

## Casos: ¿qué harías?

<details><summary><b>Te piden «una app como Uber» sin más detalle</b></summary>

1. Preguntar usuarios y volumen (¿100 o 10 millones?)
2. Preguntar qué es crítico: ¿precio, tiempo real, pagos?
3. Preguntar restricciones: plazo, equipo, nube

**Clave:** Nunca diseñes sin requisitos. Las preguntas iniciales son la mitad de la nota en una entrevista de diseño.

</details>

<details><summary><b>Dos equipos discuten «microservicios sí / no»</b></summary>

1. Volver a los requisitos no funcionales
2. Tamaño del equipo y madurez operativa
3. Escribir un ADR con las dos opciones y sus consecuencias

**Clave:** Las discusiones de tecnología se resuelven con requisitos y trade-offs, no con gustos.

</details>

<details><summary><b>Nadie sabe por qué se eligió MongoDB hace 3 años</b></summary>

1. Buscar ADRs o actas
2. Entrevistar a quien estaba
3. A partir de ahora: un ADR por decisión importante

**Clave:** Falta de registro de decisiones: el conocimiento se fue con las personas.

</details>

## Así suena un arquitecto

- **«Depende… ¿cuál es el requisito no funcional que manda aquí?»**  
  La respuesta clásica de arquitecto. Pero SIEMPRE sigue de qué depende: volumen, latencia, coste, equipo.
- **«¿Cuál es el trade-off?»**  
  Qué ganas y qué pierdes con una opción. Pregunta obligatoria en cualquier revisión de diseño.
- **«Eso es un requisito no funcional, hay que cuantificarlo»**  
  «Rápido» no vale; «el 99 % de peticiones en menos de 300 ms con 500 usuarios a la vez» sí.
- **«Dejémoslo por escrito en un ADR»**  
  Cuando se toma una decisión que costará cambiar, se documenta con su contexto.
- **«Es una decisión reversible, no le demos más vueltas»**  
  Puertas de una dirección vs dos direcciones: lo que se puede deshacer barato se decide rápido.
- **«¿Quiénes son los stakeholders?»**  
  Las personas afectadas o con voz: negocio, usuarios, seguridad, operaciones, legal.

## Trucos

- Toda respuesta de arquitecto empieza por «depende» y sigue por «de esto, esto y esto».
- Requisito no funcional sin número = deseo, no requisito.
- Las 3 preguntas mágicas: ¿cuántos usuarios?, ¿qué pasa si se cae?, ¿cuánto podemos gastar?
- Un arquitecto que no sabe explicar su diagrama en 2 minutos tiene un diagrama demasiado grande.
- Ley de Conway: tu sistema acabará pareciéndose al organigrama de tu empresa.

## Práctica

- [ ] Elige una app que uses (Spotify, Glovo…) y escribe 5 requisitos funcionales y 5 no funcionales con números.
- [ ] Escribe tu primer ADR: «Usamos Terraform para la infraestructura» (contexto, decisión, alternativas, consecuencias).
- [ ] Mira tu lab terraform-aws-app y lista 3 trade-offs que se tomaron (ej.: sin NAT Gateway para ahorrar).

## Para ampliar

- <https://martinfowler.com/architecture/>
- <https://adr.github.io/>

## Cuestionario

[Cuestionario del tema 1](../cuestionarios/tema-01.md)

**Siguiente:** [Tema 2. Diagramas y esquemas: C4, UML y ADR](tema-02.md)
