# Tema 2. Diagramas y esquemas: C4, UML y ADR
T = dict(
    lecciones=[
        L(0, "Para qué sirve un diagrama", "Para que varias personas compartan la misma idea del sistema. Cada diagrama responde a UNA pregunta para UN público: «¿con quién habla esto?», «¿qué se despliega?», «¿en qué orden pasa?»."),
        L(0, "C4 en una frase", "Cuatro niveles de zoom: Contexto (el sistema y su entorno), Contenedores (lo que se despliega), Componentes (lo de dentro de un contenedor) y Código. El 90 % del tiempo usarás los dos primeros."),
        L(0, "Lo mínimo de un buen diagrama", "Título, leyenda, nombre y tecnología en cada caja, y verbo + protocolo en cada flecha. Si alguien tiene que preguntarte qué significa un color, falta leyenda."),
        L(1, "Contexto en Mermaid", "Mermaid tiene sintaxis C4 y se pinta en GitHub, GitLab y muchas wikis. Así vive en el repo junto al código.",
          code='C4Context\n  title Tienda online - contexto\n  Person(cliente, "Cliente", "Compra productos")\n  System(tienda, "Tienda online", "Catálogo, pedidos y pagos")\n  System_Ext(pago, "Pasarela de pago", "Stripe")\n  Rel(cliente, tienda, "Compra", "HTTPS")\n  Rel(tienda, pago, "Cobra", "HTTPS/JSON")'),
        L(1, "Contenedores en Mermaid", "En el nivel 2 aparecen las apps, bases de datos y colas. Fíjate en que cada una dice su tecnología.",
          code='C4Container\n  Person(cliente, "Cliente")\n  System_Boundary(t, "Tienda online") {\n    Container(web, "Web", "React")\n    Container(api, "API Pedidos", "Java, Spring Boot")\n    ContainerDb(bd, "BD Pedidos", "PostgreSQL")\n    ContainerQueue(cola, "Eventos", "SQS")\n  }\n  Rel(cliente, web, "Usa", "HTTPS")\n  Rel(web, api, "Llama", "JSON/HTTPS")\n  Rel(api, bd, "Lee y escribe", "SQL")\n  Rel(api, cola, "Publica PedidoCreado", "AMQP")'),
        L(1, "Secuencia: el tiempo hacia abajo", "Para explicar un flujo y, sobre todo, su caso de error. Flecha continua = llamada; discontinua = respuesta; con x = fallo.",
          code="sequenceDiagram\n  participant W as Web\n  participant A as API\n  participant P as Pagos\n  W->>A: POST /pedidos\n  A->>P: cobrar\n  P--xA: timeout\n  A->>P: reintento (misma clave)\n  P-->>A: OK\n  A-->>W: 201 Created"),
        L(1, "Diagrama de despliegue", "Dónde corre cada cosa: región, VPC, subredes, zonas de disponibilidad, balanceador, clúster, base de datos primaria y réplica. Es el diagrama que pide operaciones y seguridad."),
        L(2, "Modelo de datos (ER)", "Entidades y cardinalidades. Útil para hablar del esquema sin entrar en SQL.",
          code="erDiagram\n  CLIENTE ||--o{ RESERVA : hace\n  RESERVA ||--o{ LINEA : contiene\n  HOTEL ||--o{ HABITACION : tiene"),
        L(2, "arc42", "Plantilla de documento de arquitectura en 12 secciones: objetivos, restricciones, contexto, estrategia de solución, vista de bloques, vista de ejecución, despliegue, conceptos transversales, decisiones (ADRs), requisitos de calidad, riesgos y glosario. No hay que rellenarlo todo: lo que aporte."),
        L(2, "Docs as code", "Diagramas y documentación en texto, en el repo, revisados en las PR. Así no se quedan viejos en una wiki que nadie abre."),
        L(3, "Un modelo, muchas vistas", "Con Structurizr DSL defines personas, sistemas, contenedores y relaciones UNA vez, y generas todas las vistas (contexto, contenedores, despliegue). Si cambias el modelo, cambian todas."),
        L(3, "Vistas 4+1 y ArchiMate", "4+1 (Kruchten): lógica, proceso, desarrollo, física y escenarios. ArchiMate: lenguaje de arquitectura empresarial (negocio, aplicaciones, tecnología). Los verás en empresas grandes y en arquitectura empresarial."),
    ],
    labs=[
        LAB("t2-c4", "El C4 de tu lab", "Dibujar contexto y contenedores de tu lab terraform-aws-app en Mermaid.", 40, [
            P("Abre mermaid.live o un archivo .md en VS Code con vista previa de Mermaid."),
            P("Dibuja el contexto: tú (usuaria), la tienda, GitHub, AWS y las herramientas de observabilidad.", 'C4Context\n  Person(yo, "Usuaria")\n  System(tienda, "Tienda demo")\n  System_Ext(gh, "GitHub Actions")\n  Rel(yo, tienda, "Usa", "HTTPS")'),
            P("Dibuja los contenedores: Kong, app, Prometheus, Grafana, Jaeger, Elasticsearch."),
            P("Pon tecnología en cada caja y protocolo en cada flecha. Añade una leyenda.", ok="Puedes explicar el diagrama en 2 minutos sin mirar notas."),
        ]),
        LAB("t2-secuencia", "Secuencia de una reserva con fallo", "Contar un flujo con su caso de error.", 25, [
            P("Participantes: Web, API Reservas, CRS, Pasarela de pago."),
            P("Dibuja el camino feliz.", "sequenceDiagram\n  participant W as Web\n  participant R as API Reservas\n  participant C as CRS\n  participant P as Pagos\n  W->>R: POST /reservas\n  R->>C: bloquear habitación\n  C-->>R: OK\n  R->>P: cobrar\n  P-->>R: OK\n  R-->>W: 201"),
            P("Añade el caso en que falla el cobro: ¿qué se hace con la habitación bloqueada?", ok="Aparece una compensación: liberar la habitación."),
        ]),
    ],
    retos=[
        R("Nivel 2 de C4: diagrama de…", [r"contenedor"], "contenedores"),
        R("¿Qué diagrama UML usas para contar el orden de las llamadas en el tiempo?", [r"secuencia", r"sequence"], "secuencia"),
        R("Plantilla de documentación de arquitectura con 12 secciones:", [r"arc ?42"], "arc42"),
        R("Herramienta de diagramas como código que se pinta en GitHub y empieza con «flowchart» o «sequenceDiagram»:", [r"mermaid"], "Mermaid"),
        R("¿Cuántos niveles tiene el modelo C4?", [r"^4$|cuatro"], "4"),
    ],
    averias=[
        A("En la revisión de diseño nadie entiende tu diagrama de 40 cajas.", ["Partirlo en contexto y contenedores, con leyenda y para un público", "Hacerlo más grande", "Añadir colores", "Mandarlo por email"], 0,
          "Un diagrama, una pregunta, un público."),
        A("Seguridad te pide ver dónde está expuesta la base de datos.", ["Un diagrama de despliegue con red, subredes y accesos", "El diagrama de clases", "El ER", "El diagrama de contexto"], 0,
          "La vista física (despliegue) muestra redes, zonas y quién llega a qué."),
        A("Los diagramas de la wiki están desfasados desde hace un año.", ["Moverlos a diagramas como código en el repo y revisarlos en las PR", "Borrarlos", "Pedir a alguien que los actualice cada mes", "Hacer capturas nuevas"], 0,
          "Si viven con el código, se actualizan con el código."),
    ],
    preguntas=[
        Q("En Mermaid, una flecha discontinua en un flowchart (-.->) se usa a menudo para…", ["Indicar comunicación asíncrona", "Indicar un error", "Indicar una clase abstracta", "Nada, es decoración"], "Ponlo en la leyenda para que no haya dudas."),
        Q("¿Qué aporta Structurizr frente a dibujar a mano?", ["Un modelo único del que se generan muchas vistas coherentes", "Colores más bonitos", "Exportar a PowerPoint", "Nada"], "Si cambias el modelo, cambian todas las vistas."),
        Q("El diagrama C4 nivel 3 (componentes) es sobre todo para…", ["Los desarrolladores de ese contenedor", "El CEO", "Los clientes", "El proveedor cloud"], "Zoom dentro de un contenedor."),
    ],
)
