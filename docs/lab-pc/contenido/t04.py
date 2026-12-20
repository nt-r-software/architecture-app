# Tema 4. Estilos arquitectónicos
T = dict(
    lecciones=[
        L(0, "Monolito: no es un insulto", "Un único despliegue. Fácil de desarrollar, probar, depurar y desplegar. Muchas empresas grandes funcionan con monolitos bien hechos. El problema es el monolito sin estructura (big ball of mud)."),
        L(0, "Microservicios en una frase", "Servicios pequeños, desplegables por separado, cada uno con sus datos y su equipo. Escalan y evolucionan independientes a cambio de red, consistencia eventual y mucha operación."),
        L(0, "Serverless", "Funciones (Lambda) y servicios gestionados. Sin servidores que parchear, escala a cero y pagas por uso. A cambio: arranques en frío, límites de tiempo y memoria, y dependencia del proveedor."),
        L(1, "Monolito modular", "Un despliegue, módulos con fronteras estrictas (por bounded context), cada uno con su esquema de base de datos y una API interna. Si un día hace falta, un módulo se extrae como servicio sin dolor."),
        L(1, "Database per service", "Nadie lee la tabla de otro servicio. Se pide por API o se escucha un evento. Compartir base de datos es la forma más rápida de acabar con un monolito distribuido."),
        L(1, "Event-driven", "Los servicios publican hechos («ReservaConfirmada») en un bus (EventBridge, Kafka, SNS) y otros reaccionan. Máximo desacoplamiento; a cambio, el flujo completo es más difícil de seguir: hacen falta trazas y un catálogo de eventos."),
        L(2, "Coreografía vs orquestación", "Coreografía: cada servicio reacciona por su cuenta (simple al principio, difícil de ver el proceso entero). Orquestación: un orquestador (Step Functions, Temporal) dirige los pasos (proceso visible, punto central)."),
        L(2, "CQRS", "Separar escritura (comandos, validaciones, modelo normalizado) de lectura (vistas optimizadas, a veces en otra base de datos como Elasticsearch). Útil cuando lecturas y escrituras tienen necesidades muy distintas."),
        L(2, "Event Sourcing", "Guardar la lista de eventos y calcular el estado. Auditoría perfecta y «viaje en el tiempo»; a cambio, versionado de eventos, proyecciones y una curva de aprendizaje alta."),
        L(2, "Strangler Fig", "Fachada delante del legado; cada funcionalidad nueva o migrada va al sistema nuevo; el viejo se va quedando sin tráfico hasta apagarlo. Cada paso es pequeño y reversible.",
          code="flowchart LR\n  U[Usuarios] --> F[Fachada / API Gateway]\n  F -->|/reservas| N[Servicio nuevo]\n  F -->|todo lo demás| L[Legado]"),
        L(3, "Cuándo partir un monolito", "Señales: equipos que se pisan al desplegar, partes con necesidades de escala muy distintas, ciclos de release que se bloquean. Si no hay dolor medible, mejor seguir con un monolito modular."),
        L(3, "Arquitectura y equipos", "Un servicio por equipo (o varios), nunca un servicio de varios equipos. Equipos alineados al flujo de negocio, plataforma interna para lo común (CI/CD, observabilidad). Team Topologies."),
    ],
    labs=[
        LAB("t4-tres", "Tres arquitecturas para el mismo problema", "Comparar estilos con criterio, como en una entrevista.", 45, [
            P("Problema: web de reservas de una cadena con 100 hoteles y picos de campaña."),
            P("Diseña la versión monolito modular: módulos y base de datos."),
            P("Diseña la versión microservicios: servicios, bases de datos y eventos."),
            P("Diseña la versión serverless: API Gateway, Lambdas, DynamoDB, SQS."),
            P("Haz una tabla con coste, complejidad operativa, escalado y tiempo de entrega. Elige y escribe el ADR.", ok="Tienes una decisión justificada con alternativas descartadas."),
        ]),
        LAB("t4-strangler", "Plan de Strangler Fig", "Planificar la migración de un legado por pasos.", 30, [
            P("Elige un legado: un CRS monolítico de 2008 con SOAP."),
            P("Pon una fachada delante (API Gateway) sin cambiar nada más."),
            P("Elige la primera funcionalidad a extraer (la que más duele y menos riesgo tiene: por ejemplo, la consulta de disponibilidad)."),
            P("Define cómo se mantienen los datos sincronizados (CDC o eventos) y cómo se vuelve atrás.", ok="Plan en 4-5 pasos, cada uno reversible."),
        ]),
    ],
    retos=[
        R("Patrón para migrar un legado poco a poco detrás de una fachada (en inglés):", [r"strangler"], "Strangler Fig"),
        R("Separar el modelo de escritura del de lectura (siglas):", [r"cqrs"], "CQRS"),
        R("Microservicios que hay que desplegar juntos: monolito…", [r"distribuido"], "monolito distribuido"),
        R("Retraso de la primera invocación de una función serverless (en inglés):", [r"cold ?start"], "cold start"),
        R("Guardar los eventos en vez del estado final (en inglés):", [r"event ?sourcing"], "event sourcing"),
    ],
    averias=[
        A("Cada despliegue de un servicio obliga a desplegar otros cinco a la vez.", ["Revisar BD compartida, librerías de modelo comunes y llamadas síncronas en cadena", "Desplegar más a menudo", "Unir los seis en un repo", "Subir las máquinas"], 0,
          "Síntomas de monolito distribuido: acoplamiento de datos o de contrato."),
        A("Nadie sabe en qué estado está un pedido que pasa por 7 servicios con eventos.", ["Trazas distribuidas y, si el proceso es crítico, un orquestador", "Más logs en cada servicio", "Volver a llamadas síncronas", "Un cron que lo revise"], 0,
          "Coreografía pura oculta el proceso; orquestación o buenas trazas lo hacen visible."),
        A("Una Lambda de búsqueda tarda 3 s en la primera petición tras un rato sin uso.", ["Cold start: reducir paquete, provisioned concurrency o SnapStart", "Subir el timeout", "Cambiar de región", "Añadir más memoria a la base de datos"], 0,
          "El arranque en frío es el peaje de serverless; se mitiga."),
    ],
    preguntas=[
        Q("¿Qué es mejor punto de partida para un equipo pequeño con dominio poco conocido?", ["Monolito modular", "Microservicios", "Event sourcing en todo", "Multi-región"], "Monolith first."),
        Q("La orquestación tiene como ventaja…", ["El proceso completo es visible en un sitio", "No hay ningún punto central", "Es siempre más rápida", "No necesita estado"], "Step Functions, Temporal, Camunda…"),
        Q("Event Sourcing da gratis…", ["Un historial completo y auditable de cambios", "Consultas más simples", "Menos almacenamiento", "Consistencia fuerte entre servicios"], "A cambio de complejidad."),
    ],
)
