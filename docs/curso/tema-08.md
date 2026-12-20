# Tema 8. Arquitectura cloud: AWS Well-Architected

**Prioridad:** Crítico · **Tiempo:** 1 h 30

> En la nube, la arquitectura también es coste: cada caja del diagrama tiene precio por hora. Well-Architected te da 6 pilares para revisar cualquier diseño.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. Los 6 pilares"]
  P1["2. Regiones y zonas"]
  P2["3. Red"]
  P3["4. Cómputo"]
  P4["5. Servicios gestionados"]
  P5["6. Landing zone y multi-cuenta"]
  P6["7. Infraestructura como código"]
  P7["8. FinOps"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **Los 6 pilares.** Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, optimización de costes y sostenibilidad. Una revisión Well-Architected recorre preguntas de cada uno.
2. **Regiones y zonas.** Una región (eu-west-1, Irlanda) tiene varias zonas de disponibilidad (AZ), centros de datos separados. Diseña multi-AZ siempre; multi-región si el negocio lo pide.
3. **Red.** VPC con subredes públicas (balanceador) y privadas (apps, BD). Security groups como cortafuegos. NAT, endpoints privados y, entre VPCs, peering o Transit Gateway.
4. **Cómputo.** EC2 (máquinas), contenedores (ECS, EKS, Fargate) o serverless (Lambda). De más control a menos operación.
5. **Servicios gestionados.** RDS/Aurora, DynamoDB, S3, SQS, SNS, EventBridge, ElastiCache. Usar gestionados reduce trabajo operativo: «no hagas trabajo que no te diferencia».
6. **Landing zone y multi-cuenta.** Una cuenta AWS por entorno y equipo, gobernadas con AWS Organizations, Control Tower y SCPs. Aísla fallos, permisos y costes.
7. **Infraestructura como código.** Terraform o CloudFormation/CDK: la arquitectura se versiona, se revisa en PR y se reproduce. Tu lab de Terraform es exactamente esto.
8. **FinOps.** Etiquetas, presupuestos, rightsizing, Savings Plans, Spot, apagar lo que no se usa. El arquitecto estima el coste ANTES de construir.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Nombrar los 6 pilares<br>☐ Región vs zona de disponibilidad<br>☐ IaaS, PaaS, SaaS |
| **Junior** | ☐ Dibujar una arquitectura web típica de 3 capas en AWS<br>☐ Cuándo EC2, contenedores o Lambda<br>☐ Responsabilidad compartida |
| **Senior** | ☐ Hacer una revisión Well-Architected<br>☐ Diseñar landing zone multi-cuenta<br>☐ Estimar costes con la calculadora de AWS |
| **Experto** | ☐ Estrategias de migración (las 7 R)<br>☐ Arquitecturas híbridas y multi-nube con criterio<br>☐ Plataformas internas (platform engineering) sobre la nube |

## Esquema: Revisión Well-Architected: la hoja de notas

`revision-wa-tienda.md`

```text
| Pilar                | Pregunta clave                         | Estado |
|----------------------|----------------------------------------|--------|
| Excelencia operativa | ¿Despliegas con IaC y pipelines?       | OK     |
| Seguridad            | ¿Mínimo privilegio y cifrado?          | RIESGO |
| Fiabilidad           | ¿Multi-AZ y backups probados?          | OK     |
| Rendimiento          | ¿Tipo de instancia y caché adecuados?  | MEJORA |
| Costes               | ¿Etiquetas, presupuestos, rightsizing? | OK     |
| Sostenibilidad       | ¿Apagas lo que no se usa? ¿Graviton?   | MEJORA |

Riesgo alto: la API usa una clave de acceso fija -> pasar a roles IAM
```

1. **Operaciones** (Operational excellence): Automatizar, observar y mejorar los procesos.
2. **Seguridad** (Security): Identidad, permisos, cifrado, trazabilidad.
3. **Fiabilidad** (Reliability): Recuperarse de fallos y escalar.
4. **Rendimiento y coste** (Performance & cost): Recursos adecuados y pagar solo lo necesario.
5. **Sostenibilidad** (Sustainability): Menos recursos = menos energía.
6. **Riesgos y plan** (High risk issues): La revisión acaba en una lista priorizada de mejoras.

## Casos: ¿qué harías?

<details><summary><b>La factura de AWS se duplica de un mes a otro</b></summary>

1. Cost Explorer por etiqueta y servicio
2. NAT Gateway, transferencia de datos, instancias olvidadas
3. Presupuestos y detección de anomalías

**Clave:** Falta de visibilidad de costes (FinOps).

</details>

<details><summary><b>Toda la empresa trabaja en una única cuenta de AWS</b></summary>

1. Separar cuentas por entorno (dev/pre/pro)
2. AWS Organizations + SCPs
3. Cuenta de seguridad y de logs centralizados

**Clave:** Sin landing zone: fallos, permisos y costes mezclados.

</details>

<details><summary><b>Hay que migrar 200 aplicaciones a la nube en un año</b></summary>

1. Inventario y clasificar con las 7 R
2. Rehost lo simple, refactor lo estratégico, retirar lo que no se usa
3. Oleadas de migración

**Clave:** Migración por carteras, no app a app sin plan.

</details>

## Así suena un arquitecto

- **«Pasémosle el Well-Architected»**  
  Revisar el diseño con las preguntas de los 6 pilares.
- **«Undifferentiated heavy lifting»**  
  Trabajo pesado que no te diferencia (parchear BDs): mejor delegarlo en un servicio gestionado.
- **«¿Es lift-and-shift o refactor?»**  
  Migrar tal cual (rehost) o rediseñar para la nube. Parte de las 7 R de migración.
- **«Vendor lock-in»**  
  Dependencia de un proveedor. Se acepta a cambio de velocidad; se mitiga con capas de abstracción donde importa.
- **«Shared responsibility model»**  
  AWS asegura la nube; tú aseguras lo que pones en la nube (datos, IAM, parches de tu SO).
- **«Pets vs cattle»**  
  Servidores mascota (con nombre, cuidados a mano) vs ganado (iguales, reemplazables). En la nube, ganado.

## Trucos

- Pilares: «Oye, Seguro Funciona Rápido, Cuesta poco y es Sostenible» (Operaciones, Seguridad, Fiabilidad, Rendimiento, Coste, Sostenibilidad).
- Las 7 R: Retire, Retain, Rehost, Relocate, Repurchase, Replatform, Refactor.
- NAT Gateway: el gasto silencioso favorito de AWS (~32 $/mes cada uno más tráfico).
- Multi-AZ es para fallos de centro de datos; multi-región para desastres o latencia global.
- Etiqueta TODO desde el día uno: Proyecto, Entorno, Equipo.

## Práctica

- [ ] Revisa tu lab terraform/aws con los 6 pilares: anota un punto fuerte y uno débil por pilar.
- [ ] Dibuja la arquitectura de terraform/aws del lab (VPC, subredes, ALB, ASG) como diagrama de despliegue.
- [ ] Usa la AWS Pricing Calculator para estimar la tienda: ALB, 2 EC2, RDS multi-AZ.

## Para ampliar

- <https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html>
- <https://aws.amazon.com/architecture/>

## Cuestionario

[Cuestionario del tema 8](../cuestionarios/tema-08.md)

**Siguiente:** [Tema 9. Seguridad, observabilidad y arquitectura evolutiva](tema-09.md)
