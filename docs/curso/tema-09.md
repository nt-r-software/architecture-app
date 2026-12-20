# Tema 9. Seguridad, observabilidad y arquitectura evolutiva

**Prioridad:** Importante · **Tiempo:** 1 h 15

> La seguridad y la observabilidad no se añaden al final: se diseñan. Y como el sistema va a cambiar, la arquitectura debe ser fácil de cambiar.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. Security by design"]
  P1["2. Zero Trust"]
  P2["3. Identidad: OAuth 2.0, OIDC y JWT"]
  P3["4. Threat modeling (STRIDE)"]
  P4["5. Observabilidad"]
  P5["6. Arquitectura evolutiva"]
  P6["7. Deuda técnica"]
  P7["8. Gobernanza ligera"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **Security by design.** Mínimo privilegio, defensa en profundidad (varias capas), cifrado en tránsito (TLS) y en reposo (KMS), secretos fuera del código (Secrets Manager, Vault).
2. **Zero Trust.** No confiar por estar «dentro de la red». Cada petición se autentica y autoriza. Entre servicios: mTLS o tokens.
3. **Identidad: OAuth 2.0, OIDC y JWT.** OAuth 2.0 autoriza (da permisos a una app). OpenID Connect añade autenticación (quién eres). JWT es el formato del token firmado que viaja en cada petición.
4. **Threat modeling (STRIDE).** Revisar el diagrama buscando amenazas: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. Antes de programar.
5. **Observabilidad.** Métricas, logs y trazas (los 3 pilares), con OpenTelemetry. Trazas distribuidas con un trace ID que cruza todos los servicios. SLI/SLO/SLA para medir lo que importa.
6. **Arquitectura evolutiva.** Diseñar para el cambio: decisiones reversibles, módulos sustituibles, despliegues pequeños. Fitness functions: tests automáticos que comprueban reglas de arquitectura.
7. **Deuda técnica.** Atajos que hay que pagar con intereses. Se registra, se prioriza con negocio y se paga poco a poco (regla del boy scout).
8. **Gobernanza ligera.** Principios, plantillas (golden paths), revisiones de diseño (RFC), radar tecnológico. Guardarraíles en vez de puertas: los equipos van rápido dentro de límites seguros.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Autenticación vs autorización<br>☐ Qué es el mínimo privilegio<br>☐ Métricas, logs y trazas |
| **Junior** | ☐ Flujo OAuth 2.0 authorization code con PKCE<br>☐ Qué contiene un JWT y por qué no se mete nada secreto<br>☐ SLI, SLO, SLA y error budget |
| **Senior** | ☐ Hacer un threat model STRIDE de un diagrama<br>☐ Diseñar trazabilidad de extremo a extremo<br>☐ Escribir fitness functions (ArchUnit, reglas en CI) |
| **Experto** | ☐ Zero Trust en toda la organización<br>☐ Programa de deuda técnica con negocio<br>☐ Radar tecnológico y proceso de RFC para muchos equipos |

## Esquema: Threat model STRIDE sobre un diagrama

`threat-model-pedidos.md`

```text
Flujo: App móvil -> API Gateway -> API Pedidos -> BD

S  Suplantación   : ¿y si alguien usa el token de otro?   -> OIDC + tokens cortos
T  Manipulación   : ¿y si cambian el precio en la petición? -> precio desde servidor
R  Repudio        : ¿quién canceló el pedido?               -> log de auditoría
I  Fuga de info   : ¿la API devuelve datos de otro cliente?  -> control por propietario
D  Denegación     : ¿y si nos inundan a peticiones?          -> rate limiting + WAF
E  Elevación      : ¿un cliente puede llamar a /admin?       -> roles y mínimo privilegio
```

1. **El flujo a analizar** (Data flow): Se parte del diagrama de contenedores o de flujo de datos.
2. **Identidad** (Spoofing): Autenticación fuerte.
3. **Integridad** (Tampering): Nunca confíes en lo que manda el cliente.
4. **Trazabilidad** (Repudiation): Poder demostrar quién hizo qué.
5. **Confidencialidad y disponibilidad** (Disclosure & DoS): Datos ajenos y ataques de volumen.
6. **Autorización** (Elevation of privilege): Permisos por rol y mínimo privilegio.

## Casos: ¿qué harías?

<details><summary><b>Encuentran una clave de AWS en un repositorio de GitHub</b></summary>

1. Revocar y rotar la clave YA
2. Revisar CloudTrail: ¿se usó?
3. Secretos en Secrets Manager + escáner de secretos en CI + OIDC en vez de claves

**Clave:** Secretos en el código.

</details>

<details><summary><b>Una petición tarda 8 s y nadie sabe en qué servicio</b></summary>

1. Trazas distribuidas (Jaeger, X-Ray, Datadog APM)
2. Propagar el trace ID entre servicios
3. Logs con correlation ID

**Clave:** Falta de observabilidad distribuida.

</details>

<details><summary><b>Cada equipo usa un lenguaje, una BD y un CI distinto</b></summary>

1. Radar tecnológico
2. Golden paths y plantillas
3. Principios y ADRs compartidos

**Clave:** Sin gobernanza: libertad sin guardarraíles.

</details>

## Así suena un arquitecto

- **«Least privilege»**  
  Mínimo privilegio: cada identidad solo con los permisos imprescindibles.
- **«Defensa en profundidad»**  
  Varias capas de seguridad: si una falla, la siguiente para el ataque.
- **«Hagamos un threat model antes de seguir»**  
  Revisar el diseño buscando amenazas con STRIDE.
- **«¿Tenemos trazas distribuidas?»**  
  Poder seguir una petición por todos los servicios con un trace ID.
- **«Estamos quemando el error budget»**  
  Gastando el margen de fallos que permite el SLO: toca frenar features y estabilizar.
- **«Eso es deuda técnica consciente»**  
  Atajo elegido a propósito, documentado y con plan para pagarlo.

## Trucos

- Autenticación = ¿quién eres? Autorización = ¿qué puedes hacer?
- Un JWT está firmado, no cifrado: cualquiera puede leerlo.
- STRIDE: Suplantación, Manipulación, Repudio, Fuga de información, Denegación de servicio, Elevación de privilegios.
- Monitorizar te dice QUE algo falla; observabilidad te deja preguntar POR QUÉ.
- Fitness function: un test que falla si alguien rompe una regla de arquitectura.

## Práctica

- [ ] Haz un STRIDE del diagrama de contenedores de la tienda: una amenaza por letra.
- [ ] En el lab (local/) busca una traza en Jaeger y sigue la petición por los servicios.
- [ ] Define 2 SLOs para la tienda (disponibilidad y latencia) y su error budget mensual.

## Para ampliar

- <https://owasp.org/www-project-top-ten/>
- <https://opentelemetry.io/docs/>
- <https://www.thoughtworks.com/radar>

## Cuestionario

[Cuestionario del tema 9](../cuestionarios/tema-09.md)

**Siguiente:** [Tema 10. Entrevista de diseño de sistemas y cómo hablar como arquitecto](tema-10.md)
