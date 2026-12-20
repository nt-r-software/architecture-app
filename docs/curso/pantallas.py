"""Esquemas señalados: diagramas y documentos típicos de arquitectura dibujados en texto,
con números de colores que explican cada parte. tipo 'archivo': lineas + marcas (l = índices de línea, desde 0).
"""


def M(n, es, en, d, l=None):
    x = {"n": n, "es": es, "en": en, "d": d}
    if l is not None:
        x["l"] = l if isinstance(l, list) else [l]
    return x


PANTALLAS = [
{"id": "p1-adr", "t": 1, "tipo": "archivo", "titulo": "Un ADR de verdad: así se documenta una decisión", "nombre": "docs/adr/0003-base-de-datos.md",
 "fuente": "https://github.com/joelparkerhenderson/architecture-decision-record",
 "lineas": ["# ADR-0003: PostgreSQL como base de datos de pedidos", "Estado: Aceptado · Fecha: 2026-11-04", "", "## Contexto", "Pedidos necesita transacciones (pedido + líneas + stock).", "Volumen: 50 pedidos/s en pico. Equipo con experiencia SQL.", "", "## Decisión", "Usaremos PostgreSQL gestionado (Aurora) multi-AZ.", "", "## Alternativas descartadas", "- DynamoDB: escala más, pero sin JOINs ni transacciones cómodas", "- MongoDB: el equipo no lo conoce", "", "## Consecuencias", "+ Transacciones ACID y SQL conocido", "- Escalar escrituras más allá de 1 nodo exigirá sharding"],
 "marcas": [M(1, "Título y número", "Title", "Un ADR por decisión, numerados y sin borrar nunca: si cambia, se escribe otro que lo sustituye.", 0),
            M(2, "Estado", "Status", "Propuesto, Aceptado, Rechazado o Sustituido por ADR-00X.", 1),
            M(3, "Contexto", "Context", "Los hechos y requisitos que obligan a decidir. Con números.", [3, 4, 5]),
            M(4, "Decisión", "Decision", "Qué se hace, en una o dos frases claras.", [7, 8]),
            M(5, "Alternativas", "Considered options", "Lo que se descartó y por qué. Es lo que más valor tiene dentro de un año.", [10, 11, 12]),
            M(6, "Consecuencias", "Consequences", "Lo bueno y lo malo que aceptas: el trade-off escrito.", [14, 15, 16])]},

{"id": "p2-c4-contexto", "t": 2, "tipo": "archivo", "titulo": "C4 nivel 1: diagrama de contexto", "nombre": "Pizarra · Tienda online",
 "fuente": "https://c4model.com/diagrams/system-context",
 "lineas": ["   [Persona] Cliente            [Persona] Empleado", "        |  compra productos          | gestiona catálogo", "        v                            v", "  +-------------------------------------------+", "  |     TIENDA ONLINE  [Sistema de software]  |", "  +-------------------------------------------+", "        |  cobra [HTTPS]              | envía emails [SMTP]", "        v                             v", "  [Externo] Pasarela de pago     [Externo] Servicio de email"],
 "marcas": [M(1, "Personas", "Person", "Quién usa el sistema. Con un verbo que diga para qué.", [0, 1]),
            M(2, "Tu sistema", "Software system", "UNA sola caja. En este nivel no se ven las piezas de dentro.", [3, 4, 5]),
            M(3, "Sistemas externos", "External system", "Lo que no es tuyo pero de lo que dependes. Suelen ir en gris.", 8),
            M(4, "Flechas con verbo y protocolo", "Relationship", "Qué hace la relación y por dónde: «cobra [HTTPS]».", [6, 7])]},

{"id": "p2-c4-contenedores", "t": 2, "tipo": "archivo", "titulo": "C4 nivel 2: diagrama de contenedores", "nombre": "Tienda online · Contenedores",
 "fuente": "https://c4model.com/diagrams/container",
 "lineas": ["  Cliente --HTTPS--> [Web SPA: React]", "                          | JSON/HTTPS", "                          v", "                    [API Gateway: Kong]", "                          |", "              +-----------+-----------+", "              v                       v", "     [API Pedidos: Java]      [API Catálogo: Node]", "         |  SQL      \\ publica           | SQL", "         v            \\ [AMQP]         v", "   (BD Pedidos:       [Cola: SQS]   (BD Catálogo:", "    PostgreSQL)            |         MongoDB)", "                           v", "                  [Worker Facturación]   - - -> asíncrono"],
 "marcas": [M(1, "Frontend", "Single-page app", "Lo que corre en el navegador del usuario.", 0),
            M(2, "Puerta de entrada", "API Gateway", "Autentica, limita y enruta hacia cada servicio.", 3),
            M(3, "Servicios con su tecnología", "Containers", "Cada caja dice qué es y en qué está hecha.", 7),
            M(4, "Base de datos por servicio", "Database per service", "Pedidos no lee la BD de Catálogo: cada uno la suya.", [10, 11]),
            M(5, "Comunicación asíncrona", "Message queue", "Pedidos publica y Facturación procesa a su ritmo.", [8, 9, 10, 12, 13])]},

{"id": "p2-secuencia", "t": 2, "tipo": "archivo", "titulo": "Diagrama de secuencia: un pago con reintento", "nombre": "secuencia-pago.mmd (Mermaid)",
 "fuente": "https://mermaid.js.org/syntax/sequenceDiagram.html",
 "lineas": ["sequenceDiagram", "  participant C as Cliente", "  participant P as API Pedidos", "  participant G as Pasarela pago", "  C->>P: POST /pedidos (Idempotency-Key: abc)", "  P->>G: cobrar 49,90 €", "  G--xP: timeout (2 s)", "  P->>G: reintento con backoff (misma clave)", "  G-->>P: 200 cobrado", "  P-->>C: 201 Created", "  Note over P,G: la clave evita cobrar dos veces"],
 "marcas": [M(1, "Participantes", "Participants", "Columnas: cada uno una línea de vida.", [1, 2, 3]),
            M(2, "Mensajes en orden", "Messages", "El tiempo va hacia abajo.", [4, 5]),
            M(3, "El caso de error", "Failure path", "Lo interesante de una secuencia: qué pasa cuando falla.", [6, 7]),
            M(4, "Respuestas", "Replies", "Flecha discontinua = respuesta.", [8, 9]),
            M(5, "Nota", "Note", "Aclaraciones sobre el diagrama, como la idempotencia.", 10)]},

{"id": "p3-hexagonal", "t": 3, "tipo": "archivo", "titulo": "Arquitectura hexagonal: puertos y adaptadores", "nombre": "src/ (estructura de paquetes)",
 "fuente": "https://alistair.cockburn.us/hexagonal-architecture/",
 "lineas": ["pedidos/", "├── dominio/", "│   ├── Pedido.java           agregado (reglas de negocio)", "│   ├── Dinero.java           value object", "│   └── PedidoCreado.java     evento de dominio", "├── aplicacion/", "│   ├── CrearPedido.java      caso de uso", "│   └── puertos/", "│       ├── RepositorioPedidos.java   (interfaz)", "│       └── PasarelaPago.java         (interfaz)", "└── infraestructura/", "    ├── rest/PedidoController.java     adaptador de entrada", "    ├── sql/RepositorioPostgres.java   adaptador de salida", "    └── pagos/StripeAdapter.java       adaptador de salida"],
 "marcas": [M(1, "Dominio", "Domain", "El corazón: sin imports de Spring, SQL ni HTTP.", [1, 2, 3, 4]),
            M(2, "Casos de uso", "Application services", "Orquestan el dominio para cumplir una acción de usuario.", [5, 6]),
            M(3, "Puertos", "Ports", "Interfaces que el núcleo define y necesita.", [7, 8, 9]),
            M(4, "Adaptador de entrada", "Driving adapter", "Traduce HTTP a una llamada al caso de uso.", 11),
            M(5, "Adaptadores de salida", "Driven adapters", "Implementan los puertos con tecnología concreta. Cambiables.", [12, 13])]},

{"id": "p4-estilos", "t": 4, "tipo": "archivo", "titulo": "Monolito modular vs microservicios", "nombre": "Pizarra · comparación",
 "fuente": "https://martinfowler.com/bliki/MonolithFirst.html",
 "lineas": ["MONOLITO MODULAR                 MICROSERVICIOS", "+------------------------+       [Catálogo]  [Pedidos]  [Pagos]", "| Catálogo | Pedidos     |          |          |         |", "|----------+-------------|        (BD)       (BD)      (BD)", "| Pagos    | Envíos      |          \\________|_________/", "+------------------------+               bus de eventos", "      1 despliegue                   N despliegues", "      1 base de datos                N bases de datos", "      llamadas en memoria            llamadas por red"],
 "marcas": [M(1, "Módulos con fronteras", "Modules", "Partido por dominios, pero en un único proceso.", [1, 2, 3, 4, 5]),
            M(2, "Servicios independientes", "Services", "Cada uno su despliegue y su equipo.", 1),
            M(3, "Datos", "Data ownership", "Monolito: una BD (con esquemas por módulo). Microservicios: una por servicio.", [3, 7]),
            M(4, "Comunicación", "Communication", "En memoria es rápida y fiable; por red hay latencia y fallos.", [4, 5, 8]),
            M(5, "Despliegue", "Deployment", "Uno frente a muchos: más independencia, más operación.", 6)]},

{"id": "p5-openapi", "t": 5, "tipo": "archivo", "titulo": "Un contrato de API: OpenAPI", "nombre": "openapi.yaml",
 "fuente": "https://spec.openapis.org/oas/latest.html",
 "lineas": ["openapi: 3.1.0", "info: {title: API Pedidos, version: 2.0.0}", "paths:", "  /pedidos:", "    post:", "      parameters:", "        - {name: Idempotency-Key, in: header, required: true}", "      requestBody: {$ref: '#/components/schemas/NuevoPedido'}", "      responses:", "        '201': {description: Pedido creado}", "        '400': {description: Datos no válidos}", "        '409': {description: Clave repetida con otro contenido}", "  /pedidos/{id}:", "    get:", "      responses: {'200': {}, '404': {}}"],
 "marcas": [M(1, "Versión del contrato", "API version", "Semver: un breaking change sube la versión mayor.", 1),
            M(2, "Recurso y verbo", "Path + method", "Sustantivos en plural y verbos HTTP.", [3, 4, 12, 13]),
            M(3, "Idempotencia", "Idempotency key", "El cliente manda una clave única para poder reintentar sin duplicar.", 6),
            M(4, "Cuerpo con esquema", "Request schema", "El formato se define una vez y se reutiliza.", 7),
            M(5, "Códigos de respuesta", "Status codes", "201 creado, 400 error del cliente, 404 no existe, 409 conflicto.", [8, 9, 10, 11, 14])]},

{"id": "p6-dynamo", "t": 6, "tipo": "archivo", "titulo": "Modelar para las consultas: DynamoDB single-table", "nombre": "Tabla «tienda» (DynamoDB)",
 "fuente": "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html",
 "lineas": ["PK              | SK                 | atributos", "----------------+--------------------+-------------------------", "CLIENTE#123     | PERFIL             | nombre=Ana, email=…", "CLIENTE#123     | PEDIDO#2026-12-01  | total=49,90, estado=PAGADO", "CLIENTE#123     | PEDIDO#2026-12-18  | total=12,00, estado=ENVIADO", "PRODUCTO#88     | INFO               | nombre=Taza, precio=9,90", "", "Consulta: «pedidos de un cliente, más recientes primero»", "  Query PK = CLIENTE#123 AND begins_with(SK, 'PEDIDO#')"],
 "marcas": [M(1, "Clave de partición", "Partition key", "Reparte los datos entre servidores. Debe tener muchos valores distintos.", [0, 2]),
            M(2, "Clave de ordenación", "Sort key", "Ordena dentro de la partición y permite rangos (fechas).", [3, 4]),
            M(3, "Varias entidades, una tabla", "Single-table design", "Perfil y pedidos juntos para leerlos en una sola consulta.", [2, 3, 4, 5]),
            M(4, "Patrón de acceso", "Access pattern", "Se diseña al revés que en SQL: primero las consultas.", [7, 8])]},

{"id": "p7-ha", "t": 7, "tipo": "archivo", "titulo": "Alta disponibilidad multi-AZ", "nombre": "Diagrama de despliegue · eu-west-1",
 "fuente": "https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html",
 "lineas": ["                 Usuarios", "                    |", "              [CloudFront CDN]", "                    |", "        [ALB: balanceador de carga]", "          /                     \\", "  +---- AZ a -----+       +---- AZ b -----+", "  | [EC2] [EC2]   |       | [EC2] [EC2]   |   <- Auto Scaling Group", "  | [Redis]       |       | [Redis réplica]|", "  | [RDS primaria]| ====> | [RDS standby] |   replicación síncrona", "  +---------------+       +---------------+", "  Backups a S3 (otra región)  ->  RPO 5 min · RTO 1 h"],
 "marcas": [M(1, "CDN", "Edge cache", "Sirve lo estático cerca del usuario y protege el origen.", 2),
            M(2, "Balanceador", "Load balancer", "Reparte y saca de rotación las instancias enfermas (health checks).", 4),
            M(3, "Dos zonas", "Multi-AZ", "Si cae un centro de datos, el otro sigue. Sin SPOF.", [6, 10]),
            M(4, "Autoescalado", "Auto Scaling", "Instancias sin estado que se añaden o quitan según la carga.", 7),
            M(5, "Base de datos redundante", "Standby replica", "Failover automático a la otra AZ.", 9),
            M(6, "Recuperación ante desastres", "DR", "Backups en otra región según RPO/RTO.", 11)]},

{"id": "p8-wa", "t": 8, "tipo": "archivo", "titulo": "Revisión Well-Architected: la hoja de notas", "nombre": "revision-wa-tienda.md",
 "fuente": "https://docs.aws.amazon.com/wellarchitected/latest/framework/the-pillars-of-the-framework.html",
 "lineas": ["| Pilar                | Pregunta clave                         | Estado |", "|----------------------|----------------------------------------|--------|", "| Excelencia operativa | ¿Despliegas con IaC y pipelines?       | OK     |", "| Seguridad            | ¿Mínimo privilegio y cifrado?          | RIESGO |", "| Fiabilidad           | ¿Multi-AZ y backups probados?          | OK     |", "| Rendimiento          | ¿Tipo de instancia y caché adecuados?  | MEJORA |", "| Costes               | ¿Etiquetas, presupuestos, rightsizing? | OK     |", "| Sostenibilidad       | ¿Apagas lo que no se usa? ¿Graviton?   | MEJORA |", "", "Riesgo alto: la API usa una clave de acceso fija -> pasar a roles IAM"],
 "marcas": [M(1, "Operaciones", "Operational excellence", "Automatizar, observar y mejorar los procesos.", 2),
            M(2, "Seguridad", "Security", "Identidad, permisos, cifrado, trazabilidad.", 3),
            M(3, "Fiabilidad", "Reliability", "Recuperarse de fallos y escalar.", 4),
            M(4, "Rendimiento y coste", "Performance & cost", "Recursos adecuados y pagar solo lo necesario.", [5, 6]),
            M(5, "Sostenibilidad", "Sustainability", "Menos recursos = menos energía.", 7),
            M(6, "Riesgos y plan", "High risk issues", "La revisión acaba en una lista priorizada de mejoras.", 9)]},

{"id": "p9-stride", "t": 9, "tipo": "archivo", "titulo": "Threat model STRIDE sobre un diagrama", "nombre": "threat-model-pedidos.md",
 "fuente": "https://owasp.org/www-community/Threat_Modeling_Process",
 "lineas": ["Flujo: App móvil -> API Gateway -> API Pedidos -> BD", "", "S  Suplantación   : ¿y si alguien usa el token de otro?   -> OIDC + tokens cortos", "T  Manipulación   : ¿y si cambian el precio en la petición? -> precio desde servidor", "R  Repudio        : ¿quién canceló el pedido?               -> log de auditoría", "I  Fuga de info   : ¿la API devuelve datos de otro cliente?  -> control por propietario", "D  Denegación     : ¿y si nos inundan a peticiones?          -> rate limiting + WAF", "E  Elevación      : ¿un cliente puede llamar a /admin?       -> roles y mínimo privilegio"],
 "marcas": [M(1, "El flujo a analizar", "Data flow", "Se parte del diagrama de contenedores o de flujo de datos.", 0),
            M(2, "Identidad", "Spoofing", "Autenticación fuerte.", 2),
            M(3, "Integridad", "Tampering", "Nunca confíes en lo que manda el cliente.", 3),
            M(4, "Trazabilidad", "Repudiation", "Poder demostrar quién hizo qué.", 4),
            M(5, "Confidencialidad y disponibilidad", "Disclosure & DoS", "Datos ajenos y ataques de volumen.", [5, 6]),
            M(6, "Autorización", "Elevation of privilege", "Permisos por rol y mínimo privilegio.", 7)]},

{"id": "p10-pizarra", "t": 10, "tipo": "archivo", "titulo": "La pizarra de una entrevista: acortador de URLs", "nombre": "Pizarra · 45 minutos",
 "fuente": "https://github.com/donnemartin/system-design-primer",
 "lineas": ["REQUISITOS: acortar URL, redirigir, caducidad · 99,9 % · p99 < 100 ms", "NÚMEROS: 100 M URLs/mes ≈ 40 escrituras/s · lectura x100 ≈ 4 000/s", "          5 años ≈ 6 000 M URLs x 500 B ≈ 3 TB", "API: POST /urls {largo} -> {codigo} · GET /{codigo} -> 301", "", "Cliente -> CDN -> ALB -> [API x N] -> [Redis caché] -> [BD clave-valor]", "                                   \\-> [Generador de IDs (base62)]", "", "PROFUNDIZAR: IDs únicos sin colisiones · caché de las más usadas", "TRADE-OFFS: 301 (cachea, menos analítica) vs 302 (más carga, más datos)"],
 "marcas": [M(1, "Requisitos", "Requirements", "Primero, y con números de calidad.", 0),
            M(2, "Estimaciones", "Capacity estimation", "Peticiones/s y almacenamiento en voz alta.", [1, 2]),
            M(3, "API", "API design", "Aterriza el problema en 2 endpoints.", 3),
            M(4, "Diseño de alto nivel", "High-level design", "El recorrido de una petición de punta a punta.", [5, 6]),
            M(5, "Profundizar", "Deep dive", "Las partes difíciles de ESTE sistema.", 8),
            M(6, "Trade-offs", "Trade-offs", "Decir qué ganas y qué pierdes con cada opción.", 9)]},
]
