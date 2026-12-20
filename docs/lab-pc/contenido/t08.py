# Tema 8. Arquitectura cloud: AWS Well-Architected
T = dict(
    lecciones=[
        L(0, "Los 6 pilares", "Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, optimización de costes y sostenibilidad. Úsalos como lista de comprobación de cualquier diseño, en AWS o fuera."),
        L(0, "Región, AZ y edge", "Región = zona geográfica (eu-west-1, eu-south-2 en España). AZ = centros de datos aislados dentro de la región. Edge = puntos de presencia de CloudFront cerca del usuario."),
        L(0, "IaaS, PaaS, SaaS y serverless", "De más control a menos gestión: EC2 → ECS/EKS → Fargate/Beanstalk → Lambda y servicios gestionados → SaaS. Cuanto más arriba, menos trabajo operativo y menos control."),
        L(1, "La web de 3 capas en AWS", "CloudFront + WAF → ALB en subredes públicas → app en ECS/EC2 en subredes privadas multi-AZ → Aurora multi-AZ + ElastiCache. Secretos en Secrets Manager, logs y métricas en CloudWatch.",
          code="flowchart LR\n  U[Usuario] --> CF[CloudFront + WAF]\n  CF --> ALB\n  ALB --> ECS[ECS Fargate x N]\n  ECS --> R[(ElastiCache)]\n  ECS --> DB[(Aurora multi-AZ)]\n  ECS -.-> Q[SQS] -.-> W[Worker]"),
        L(1, "Responsabilidad compartida", "AWS: hardware, red física, hipervisor, servicios gestionados. Tú: datos, IAM, configuración de red, parches de tus EC2, cifrado. Cuanto más gestionado el servicio, menos te toca."),
        L(1, "Mensajería en AWS", "SQS (cola), SNS (pub/sub), EventBridge (bus de eventos con reglas), Kinesis/MSK (streaming). Step Functions para orquestar."),
        L(2, "Landing zone", "AWS Organizations con cuentas separadas: gestión, seguridad, logs, red compartida y cargas por equipo y entorno. Control Tower la crea; SCPs ponen límites (regiones permitidas, nada de borrar CloudTrail)."),
        L(2, "Las 7 R de migración", "Retire (apagar), Retain (dejar), Rehost (lift-and-shift), Relocate, Repurchase (pasar a SaaS), Replatform (pequeños cambios, por ejemplo a RDS), Refactor (rediseñar). Se clasifica la cartera y se migra en oleadas."),
        L(2, "FinOps del arquitecto", "Estimar con la Pricing Calculator antes de construir. Etiquetas desde el día uno. Savings Plans para la base, Spot para lo interrumpible, Graviton, apagar entornos de noche, S3 con ciclo de vida. Ojo a NAT Gateway y tráfico entre AZ."),
        L(3, "Multi-región", "Para DR o latencia global. Aurora Global Database, DynamoDB global tables, Route 53 con failover o latencia. El reto: datos y consistencia entre regiones, y probar el failover de verdad."),
        L(3, "Platform engineering", "Una plataforma interna (portal tipo Backstage, plantillas, pipelines, observabilidad incluida) para que los equipos creen servicios en minutos con lo correcto por defecto. El arquitecto define los golden paths."),
    ],
    labs=[
        LAB("t8-wa", "Revisión Well-Architected de tu lab", "Pasar los 6 pilares por tu proyecto terraform-aws-app.", 40, [
            P("Abre la Well-Architected Tool en la consola de AWS (es gratis) o usa una tabla en Markdown."),
            P("Para cada pilar, escribe un punto fuerte y un riesgo de tu lab.", "| Pilar | Fuerte | Riesgo |\n|---|---|---|\n| Seguridad | OIDC sin claves | ... |\n| Costes | Presupuestos y alertas | ... |"),
            P("Prioriza los 3 riesgos más altos y escribe una acción para cada uno."),
            P("Prepárate para contarlo en 2 minutos en una entrevista.", ok="Tienes una historia de mejora concreta con los pilares."),
        ]),
        LAB("t8-coste", "Estima el coste antes de construir", "Usar la AWS Pricing Calculator.", 25, [
            P("Abre calculator.aws."),
            P("Añade: ALB, 2 tareas Fargate (0,5 vCPU, 1 GB), Aurora PostgreSQL multi-AZ pequeña, ElastiCache pequeña, CloudFront 100 GB."),
            P("Anota el total mensual y qué pieza pesa más."),
            P("Propón 2 ahorros (Savings Plans, Graviton, apagar pre por la noche) y recalcula.", ok="Puedes justificar el coste de tu arquitectura con números."),
        ]),
    ],
    retos=[
        R("¿Cuántos pilares tiene AWS Well-Architected?", [r"^6$|^seis$"], "6"),
        R("Migrar tal cual a la nube, sin rediseñar (en inglés, con guiones o sin):", [r"lift.?and.?shift", r"rehost"], "lift-and-shift"),
        R("Política de AWS Organizations que limita lo que pueden hacer las cuentas (siglas):", [r"\bscp\b", r"service control polic"], "SCP"),
        R("Entorno multi-cuenta preparado y gobernado desde el inicio (en inglés):", [r"landing ?zone"], "landing zone"),
        R("Práctica de gestionar el coste de la nube entre técnicos y finanzas:", [r"finops"], "FinOps"),
    ],
    averias=[
        A("Un desarrollador borró por error la base de datos de producción desde su usuario de desarrollo.", ["Cuentas separadas por entorno, mínimo privilegio y SCPs", "Quitarle el ordenador", "Hacer backups más a menudo y ya", "Prohibir AWS"], 0,
          "El aislamiento por cuentas reduce el blast radius."),
        A("La factura de transferencia de datos es enorme sin saber por qué.", ["Revisar NAT Gateway, tráfico entre AZ y salida a internet; usar VPC endpoints", "Cambiar de región", "Apagar CloudWatch", "Reducir instancias"], 0,
          "Los endpoints de VPC para S3/DynamoDB evitan pasar por NAT."),
        A("Hay que mover 150 aplicaciones a AWS en 12 meses.", ["Inventario, clasificar con las 7 R y migrar en oleadas", "Rehost de todo el mismo fin de semana", "Refactor de todas a microservicios", "Empezar por la más crítica sin plan"], 0,
          "Migración por carteras con un plan."),
    ],
    preguntas=[
        Q("¿Qué servicio de AWS orquesta pasos de un proceso (sagas, flujos)?", ["Step Functions", "SNS", "CloudFront", "Route 53"], "Máquinas de estado gestionadas."),
        Q("Para que el tráfico a S3 desde subredes privadas no pase por NAT…", ["VPC endpoint de tipo gateway para S3", "Una IP pública", "Un segundo NAT", "CloudFront"], "Gratis y más seguro."),
        Q("Replatform es…", ["Migrar con pequeños cambios (por ejemplo, la BD a RDS)", "Apagar la aplicación", "Reescribirla entera", "Comprar un SaaS"], "Una de las 7 R."),
    ],
)
