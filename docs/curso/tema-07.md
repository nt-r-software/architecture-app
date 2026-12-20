# Tema 7. Escalabilidad, rendimiento y resiliencia

**Prioridad:** Crítico · **Tiempo:** 1 h 30

> Diseña para que falle: todo se rompe tarde o temprano. Un buen sistema escala horizontalmente, aísla fallos y se recupera solo antes de que el usuario lo note.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. Escalar vertical vs horizontal"]
  P1["2. Balanceo y autoescalado"]
  P2["3. Latencia y throughput"]
  P3["4. CDN y caché en el borde"]
  P4["5. Patrones de resiliencia"]
  P5["6. Degradación elegante"]
  P6["7. Alta disponibilidad"]
  P7["8. Recuperación ante desastres"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **Escalar vertical vs horizontal.** Vertical (scale up): máquina más grande, sencillo pero con techo. Horizontal (scale out): más máquinas iguales detrás de un balanceador. Exige servicios sin estado (stateless).
2. **Balanceo y autoescalado.** El balanceador reparte tráfico y quita instancias enfermas (health checks). El autoescalado añade o quita instancias según CPU, peticiones o cola.
3. **Latencia y throughput.** Latencia: cuánto tarda una petición (mira p95/p99, no la media). Throughput: cuántas por segundo. Haz estimaciones de capacidad (back-of-the-envelope).
4. **CDN y caché en el borde.** Contenido estático (y a veces dinámico) servido cerca del usuario (CloudFront). Menos latencia y menos carga en el origen.
5. **Patrones de resiliencia.** Timeouts siempre; reintentos con backoff exponencial y jitter; circuit breaker para dejar de llamar a lo que falla; bulkhead para aislar recursos; rate limiting para protegerte.
6. **Degradación elegante.** Si falla lo secundario, sigue lo principal: sin recomendaciones, la tienda vende igual. Fallbacks y feature flags.
7. **Alta disponibilidad.** Sin punto único de fallo (SPOF): varias instancias en varias zonas de disponibilidad (multi-AZ). Disponibilidad 99,9 % = 8,7 h caído al año; 99,99 % = 52 min.
8. **Recuperación ante desastres.** RTO (cuánto tardas en volver) y RPO (cuántos datos pierdes). Estrategias de menos a más caro: backup & restore, pilot light, warm standby, multi-región activo-activo.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Vertical vs horizontal<br>☐ Qué hace un balanceador<br>☐ Qué es un SPOF |
| **Junior** | ☐ Stateless y dónde guardar la sesión<br>☐ Timeouts, reintentos y circuit breaker<br>☐ Calcular minutos de caída de un SLA |
| **Senior** | ☐ Estimaciones de capacidad (QPS, almacenamiento, ancho de banda)<br>☐ Elegir estrategia de DR según RTO/RPO y coste<br>☐ Pruebas de carga y percentiles |
| **Experto** | ☐ Chaos engineering y game days<br>☐ Arquitectura basada en celdas (cell-based) y shuffle sharding<br>☐ Multi-región activo-activo con resolución de conflictos |

## Esquema: Alta disponibilidad multi-AZ

`Diagrama de despliegue · eu-west-1`

```text
                 Usuarios
                    |
              [CloudFront CDN]
                    |
        [ALB: balanceador de carga]
          /                     \
  +---- AZ a -----+       +---- AZ b -----+
  | [EC2] [EC2]   |       | [EC2] [EC2]   |   <- Auto Scaling Group
  | [Redis]       |       | [Redis réplica]|
  | [RDS primaria]| ====> | [RDS standby] |   replicación síncrona
  +---------------+       +---------------+
  Backups a S3 (otra región)  ->  RPO 5 min · RTO 1 h
```

1. **CDN** (Edge cache): Sirve lo estático cerca del usuario y protege el origen.
2. **Balanceador** (Load balancer): Reparte y saca de rotación las instancias enfermas (health checks).
3. **Dos zonas** (Multi-AZ): Si cae un centro de datos, el otro sigue. Sin SPOF.
4. **Autoescalado** (Auto Scaling): Instancias sin estado que se añaden o quitan según la carga.
5. **Base de datos redundante** (Standby replica): Failover automático a la otra AZ.
6. **Recuperación ante desastres** (DR): Backups en otra región según RPO/RTO.

## Casos: ¿qué harías?

<details><summary><b>Al escalar a 4 instancias, los usuarios pierden la sesión</b></summary>

1. ¿La sesión está en memoria de la instancia?
2. Moverla a Redis/DynamoDB o usar tokens
3. Sticky sessions solo como parche

**Clave:** Servicio con estado: impide escalar horizontalmente.

</details>

<details><summary><b>Un servicio lento hace caer a todos los que lo llaman</b></summary>

1. Timeouts en los clientes
2. Circuit breaker y bulkhead
3. ¿Reintentos que multiplican la carga?

**Clave:** Fallo en cascada.

</details>

<details><summary><b>Tras una caída, al volver el servicio se cae otra vez</b></summary>

1. Todos los clientes reintentan a la vez (thundering herd)
2. Backoff con jitter
3. Arranque gradual y rate limiting

**Clave:** Estampida de reintentos.

</details>

<details><summary><b>Negocio pide «cero pérdida de datos y cero caída» con presupuesto mínimo</b></summary>

1. Traducir a RTO/RPO en minutos
2. Precio de cada estrategia de DR
3. Negociar: ¿qué cuesta 1 hora caídos?

**Clave:** Requisito no funcional irreal: se negocia con números.

</details>

## Así suena un arquitecto

- **«¿Cuál es el p99?»**  
  La latencia del 1 % de peticiones más lentas. La media engaña.
- **«Eso es un SPOF»**  
  Single Point of Failure: si se cae, cae todo. Hay que duplicarlo.
- **«Reintentos con backoff exponencial y jitter»**  
  Esperar 1 s, 2 s, 4 s… con un poco de aleatoriedad para no atacar todos a la vez.
- **«Abramos el circuit breaker»**  
  Dejar de llamar a un servicio que falla y responder con un fallback, para no hundirlo más.
- **«Hagamos un cálculo servilleta»**  
  Back-of-the-envelope: 1 M usuarios × 10 peticiones/día ≈ 116 peticiones/s de media.
- **«¿Qué RTO y RPO pide negocio?»**  
  Tiempo de recuperación y pérdida de datos aceptables. Deciden la estrategia de DR y su precio.

## Trucos

- Cada 9 extra de disponibilidad cuesta aproximadamente 10 veces más.
- Sin timeout no hay resiliencia: el valor por defecto suele ser infinito.
- Escalar horizontalmente empieza por quitar el estado de las instancias.
- Un día tiene ~86 400 s: para pasar de peticiones/día a por segundo divide entre 100 000 y ya tienes la idea.
- Pilot light: la luz del piloto de la caldera; lo mínimo encendido para arrancar rápido.

## Práctica

- [ ] En terraform/aws del lab: ALB + ASG multi-AZ. Dibuja qué pasa si se cae una AZ.
- [ ] Calcula: 2 M usuarios al día, 20 peticiones cada uno, pico ×3. ¿Cuántas peticiones/s en el pico?
- [ ] Escribe el plan de DR de la tienda con RTO 1 h y RPO 5 min. ¿Qué estrategia eliges?

## Para ampliar

- <https://sre.google/sre-book/table-of-contents/>
- <https://aws.amazon.com/builders-library/>

## Cuestionario

[Cuestionario del tema 7](../cuestionarios/tema-07.md)

**Siguiente:** [Tema 8. Arquitectura cloud: AWS Well-Architected](tema-08.md)
