"""Los 10 temas del curso de arquitectura de software.

Campos de cada tema:
  flujo     pasos de «Cómo funciona» (t = título, d = explicación)
  niveles   Cero → Junior → Senior → Experto: lo que tienes que dominar
  comandos  «Así suena un arquitecto»: frase de jerga (c) y qué quiere decir (q)
  sipasa    casos: situación (s), qué mirarías (m) y la clave (c)
  trucos    frases cortas para recordar
  practica  ejercicios para hacer con papel o con tu lab
  urls      fuentes para ampliar
"""

TEMAS = [
# ------------------------------------------------------------------ 1
{"n": 1, "titulo": "Qué hace un arquitecto de software", "tiempo": "30 min", "peso": "Base",
 "frase": "Un arquitecto no elige la tecnología de moda: entiende el problema, decide qué atributos de calidad importan y explica qué sacrifica a cambio (trade-offs).",
 "flujo": [
  {"t": "Entender el negocio", "d": "Antes de dibujar cajas: ¿quién usa el sistema, qué gana la empresa, qué pasa si se cae? Se habla con producto, negocio y usuarios (stakeholders)."},
  {"t": "Requisitos funcionales", "d": "Lo que el sistema HACE: «el cliente puede pagar con tarjeta», «el admin descarga un informe». Suelen venir en historias de usuario."},
  {"t": "Requisitos no funcionales", "d": "CÓMO de bien lo hace: rendimiento, disponibilidad, seguridad, coste, mantenibilidad. Son los que más mueven la arquitectura. También se llaman atributos de calidad o «-ilities»."},
  {"t": "Restricciones", "d": "Lo que no se negocia: presupuesto, plazo, equipo que hay, normativa (RGPD, PCI), «todo debe ir en AWS»."},
  {"t": "Opciones y trade-offs", "d": "Se comparan 2 o 3 alternativas. Ninguna es perfecta: microservicios dan escalado independiente pero más complejidad operativa. Se elige sabiendo qué se pierde."},
  {"t": "Decidir y documentar", "d": "La decisión se escribe en un ADR (Architecture Decision Record): contexto, decisión, consecuencias. Así dentro de un año alguien sabe POR QUÉ."},
  {"t": "Comunicar", "d": "Diagramas (C4), presentaciones y conversaciones adaptadas a cada público: el CTO quiere coste y riesgo; los devs quieren contratos y límites."},
  {"t": "Acompañar y evolucionar", "d": "La arquitectura no se entrega y se olvida: revisas código, resuelves dudas, mides y ajustas. Arquitectura evolutiva."}],
 "niveles": [
  {"n": "Cero", "p": ["Distinguir requisito funcional y no funcional", "Explicar qué es un trade-off con un ejemplo", "Saber qué tipos de arquitecto existen"]},
  {"n": "Junior", "p": ["Listar los atributos de calidad típicos", "Leer un ADR y un diagrama C4", "Hacer preguntas de requisitos antes de diseñar"]},
  {"n": "Senior", "p": ["Escribir ADRs con alternativas descartadas", "Convertir «tiene que ir rápido» en un número medible (p99 < 300 ms)", "Hablar con negocio en términos de coste y riesgo"]},
  {"n": "Experto", "p": ["Definir principios de arquitectura para varios equipos", "Gobernanza ligera: guardarraíles en vez de aprobaciones", "Alinear arquitectura y organización (ley de Conway)"]}],
 "comandos": [
  {"c": "«Depende… ¿cuál es el requisito no funcional que manda aquí?»", "q": "La respuesta clásica de arquitecto. Pero SIEMPRE sigue de qué depende: volumen, latencia, coste, equipo."},
  {"c": "«¿Cuál es el trade-off?»", "q": "Qué ganas y qué pierdes con una opción. Pregunta obligatoria en cualquier revisión de diseño."},
  {"c": "«Eso es un requisito no funcional, hay que cuantificarlo»", "q": "«Rápido» no vale; «el 99 % de peticiones en menos de 300 ms con 500 usuarios a la vez» sí."},
  {"c": "«Dejémoslo por escrito en un ADR»", "q": "Cuando se toma una decisión que costará cambiar, se documenta con su contexto."},
  {"c": "«Es una decisión reversible, no le demos más vueltas»", "q": "Puertas de una dirección vs dos direcciones: lo que se puede deshacer barato se decide rápido."},
  {"c": "«¿Quiénes son los stakeholders?»", "q": "Las personas afectadas o con voz: negocio, usuarios, seguridad, operaciones, legal."}],
 "sipasa": [
  {"s": "Te piden «una app como Uber» sin más detalle", "m": ["Preguntar usuarios y volumen (¿100 o 10 millones?)", "Preguntar qué es crítico: ¿precio, tiempo real, pagos?", "Preguntar restricciones: plazo, equipo, nube"], "c": "Nunca diseñes sin requisitos. Las preguntas iniciales son la mitad de la nota en una entrevista de diseño."},
  {"s": "Dos equipos discuten «microservicios sí / no»", "m": ["Volver a los requisitos no funcionales", "Tamaño del equipo y madurez operativa", "Escribir un ADR con las dos opciones y sus consecuencias"], "c": "Las discusiones de tecnología se resuelven con requisitos y trade-offs, no con gustos."},
  {"s": "Nadie sabe por qué se eligió MongoDB hace 3 años", "m": ["Buscar ADRs o actas", "Entrevistar a quien estaba", "A partir de ahora: un ADR por decisión importante"], "c": "Falta de registro de decisiones: el conocimiento se fue con las personas."}],
 "trucos": [
  "Toda respuesta de arquitecto empieza por «depende» y sigue por «de esto, esto y esto».",
  "Requisito no funcional sin número = deseo, no requisito.",
  "Las 3 preguntas mágicas: ¿cuántos usuarios?, ¿qué pasa si se cae?, ¿cuánto podemos gastar?",
  "Un arquitecto que no sabe explicar su diagrama en 2 minutos tiene un diagrama demasiado grande.",
  "Ley de Conway: tu sistema acabará pareciéndose al organigrama de tu empresa."],
 "practica": [
  "Elige una app que uses (Spotify, Glovo…) y escribe 5 requisitos funcionales y 5 no funcionales con números.",
  "Escribe tu primer ADR: «Usamos Terraform para la infraestructura» (contexto, decisión, alternativas, consecuencias).",
  "Mira tu lab terraform-aws-app y lista 3 trade-offs que se tomaron (ej.: sin NAT Gateway para ahorrar)."],
 "urls": ["https://martinfowler.com/architecture/", "https://adr.github.io/"]},

# ------------------------------------------------------------------ 2
{"n": 2, "titulo": "Diagramas y esquemas: C4, UML y ADR", "tiempo": "1 h", "peso": "Crítico",
 "frase": "Un diagrama es una conversación congelada: cada uno responde a UNA pregunta para UN público. C4 hace zoom como Google Maps: contexto → contenedores → componentes → código.",
 "flujo": [
  {"t": "C4 nivel 1: Contexto", "d": "Tu sistema como una sola caja, rodeada de personas y sistemas externos (pasarela de pago, correo). Para negocio: «¿qué es esto y con quién habla?»."},
  {"t": "C4 nivel 2: Contenedores", "d": "Las piezas que se despliegan: web SPA, API, base de datos, cola, worker. Cada flecha dice protocolo (HTTPS/JSON, SQL, AMQP). Es el diagrama más útil del día a día."},
  {"t": "C4 nivel 3: Componentes", "d": "Zoom a un contenedor: sus módulos internos (controlador de pedidos, servicio de pagos, repositorio). Para los desarrolladores de ese servicio."},
  {"t": "C4 nivel 4: Código", "d": "Clases y tablas. Casi nunca se dibuja a mano: lo genera el IDE. Solo para partes complicadas."},
  {"t": "Diagrama de secuencia (UML)", "d": "Quién llama a quién y en qué orden, con el tiempo hacia abajo. Ideal para explicar un flujo: login, pago, saga."},
  {"t": "Diagrama de despliegue / infraestructura", "d": "Dónde corre cada cosa: VPC, subredes, zonas de disponibilidad, balanceador, clúster. Lo que dibujas con iconos de AWS."},
  {"t": "Modelo de datos (ER)", "d": "Entidades, atributos y relaciones (1:N, N:M). Se usa para hablar del esquema de la base de datos."},
  {"t": "ADR y arc42", "d": "Los diagramas van acompañados de texto: ADRs para decisiones y arc42 como plantilla de documento de arquitectura completo (12 secciones)."}],
 "niveles": [
  {"n": "Cero", "p": ["Nombrar los 4 niveles de C4", "Leer un diagrama de secuencia", "Saber qué es un ADR"]},
  {"n": "Junior", "p": ["Dibujar el diagrama de contexto y contenedores de un sistema que conoces", "Poner leyenda, protocolo en cada flecha y título", "Usar diagramas como código (Mermaid, PlantUML, Structurizr)"]},
  {"n": "Senior", "p": ["Elegir el diagrama según el público", "Mantener los diagramas junto al código (docs as code)", "Escribir un documento de arquitectura con arc42"]},
  {"n": "Experto", "p": ["Un modelo, muchas vistas (Structurizr DSL)", "Vistas 4+1 de Kruchten y ArchiMate para arquitectura empresarial", "Diagramas que se validan contra el sistema real"]}],
 "comandos": [
  {"c": "«Bájame al nivel de contenedores»", "q": "Pide el diagrama C4 nivel 2: qué se despliega y cómo se habla."},
  {"c": "«¿Esa flecha es síncrona o asíncrona?»", "q": "Pregunta clave en cualquier diagrama: cambia la disponibilidad y la latencia."},
  {"c": "«Este diagrama no tiene leyenda»", "q": "Crítica clásica: sin leyenda nadie sabe qué significa un color o una línea discontinua."},
  {"c": "«Hagamos un diagrama de secuencia del happy path y luego del caso de error»", "q": "El camino feliz y qué pasa cuando algo falla (timeouts, reintentos)."},
  {"c": "«Diagrams as code»", "q": "Diagramas escritos en texto (Mermaid, PlantUML) y versionados en git, como el resto del código."},
  {"c": "«¿Dónde está el boundary del sistema?»", "q": "El límite: qué es tuyo y qué es externo. En C4 es la caja que agrupa los contenedores."}],
 "sipasa": [
  {"s": "Tu diagrama tiene 40 cajas y nadie lo entiende", "m": ["¿Para quién es?", "Partirlo en niveles C4: contexto y contenedores", "Quitar lo que no responde a la pregunta del diagrama"], "c": "Mezclar niveles de abstracción en un mismo diagrama."},
  {"s": "Te piden explicar cómo funciona el login con SSO", "m": ["Diagrama de secuencia", "Actores: navegador, app, proveedor de identidad (IdP)", "Pasos: redirección, login, código, token"], "c": "Los flujos en el tiempo se cuentan con secuencia, no con cajas."},
  {"s": "Los diagramas de Confluence están desactualizados", "m": ["Pasarlos a diagramas como código en el repo", "Revisarlos en las PR", "Generar lo que se pueda (infra, modelo de datos)"], "c": "Documentación separada del código = documentación muerta."}],
 "trucos": [
  "C4 = Contexto, Contenedores, Componentes, Código. Como hacer zoom en Google Maps.",
  "Cada flecha con verbo y protocolo: «Envía pedidos [HTTPS/JSON]».",
  "Un diagrama, una pregunta, un público.",
  "Contenedor en C4 NO es contenedor Docker: es cualquier cosa desplegable (app, BD, función).",
  "En la entrevista, dibuja primero cajas grandes; detalla solo donde te pregunten."],
 "practica": [
  "Dibuja en Mermaid el C4 de contexto y contenedores de tu lab (tienda, Kong, Kubernetes, observabilidad).",
  "Diagrama de secuencia de un pedido: usuario → Kong → API → cola → worker → BD.",
  "Escribe 3 ADRs para tu lab en docs/adr/0001-…md con la plantilla de Michael Nygard."],
 "urls": ["https://c4model.com/", "https://arc42.org/", "https://mermaid.js.org/"]},

# ------------------------------------------------------------------ 3
{"n": 3, "titulo": "Principios de diseño: SOLID, DDD y hexagonal", "tiempo": "1 h 30", "peso": "Crítico",
 "frase": "Buen diseño = alta cohesión y bajo acoplamiento: cada pieza hace una cosa bien y depende lo menos posible de las demás. Todo lo demás (SOLID, DDD, hexagonal) son formas de conseguirlo.",
 "flujo": [
  {"t": "Cohesión y acoplamiento", "d": "Cohesión: lo que cambia junto, vive junto. Acoplamiento: cuánto se rompe una pieza si cambias otra. Buscas alta cohesión y bajo acoplamiento."},
  {"t": "SOLID", "d": "5 principios de diseño orientado a objetos: responsabilidad única, abierto/cerrado, sustitución de Liskov, segregación de interfaces e inversión de dependencias."},
  {"t": "KISS, DRY, YAGNI", "d": "Hazlo simple; no repitas conocimiento; no construyas lo que aún no necesitas. Los tres frenan la sobreingeniería."},
  {"t": "Capas", "d": "Presentación → negocio → datos. Cada capa solo habla con la de abajo. Sencillo, pero el negocio acaba dependiendo de la base de datos."},
  {"t": "Hexagonal (puertos y adaptadores)", "d": "El dominio en el centro, sin saber nada de frameworks. Habla con el exterior por puertos (interfaces) que implementan adaptadores (REST, SQL, Kafka). Cambiar de BD no toca el negocio."},
  {"t": "Clean / Onion Architecture", "d": "La misma idea en círculos: las dependencias SIEMPRE apuntan hacia dentro, hacia el dominio. Entidades → casos de uso → adaptadores → frameworks."},
  {"t": "DDD estratégico", "d": "Domain-Driven Design: partir el negocio en subdominios y bounded contexts, cada uno con su lenguaje ubicuo. «Cliente» no significa lo mismo en Ventas que en Soporte."},
  {"t": "DDD táctico", "d": "Dentro de un contexto: entidades (con identidad), value objects (sin identidad, inmutables), agregados (frontera de consistencia), repositorios y eventos de dominio."}],
 "niveles": [
  {"n": "Cero", "p": ["Explicar acoplamiento y cohesión con un ejemplo", "Decir qué significa cada letra de SOLID", "KISS, DRY y YAGNI"]},
  {"n": "Junior", "p": ["Dibujar una arquitectura hexagonal con puertos y adaptadores", "Inyección de dependencias", "Distinguir entidad y value object"]},
  {"n": "Senior", "p": ["Encontrar bounded contexts con un Event Storming", "Diseñar agregados pequeños", "Context map: shared kernel, ACL, customer/supplier"]},
  {"n": "Experto", "p": ["Usar DDD para decidir los límites de microservicios", "Saber cuándo NO aplicar DDD (CRUD simple)", "Medir acoplamiento (dependencias, cambios conjuntos en git)"]}],
 "comandos": [
  {"c": "«Esto está muy acoplado»", "q": "Cambiar una cosa obliga a cambiar muchas otras. La crítica de diseño más habitual."},
  {"c": "«Viola el Single Responsibility»", "q": "La clase o servicio tiene más de un motivo para cambiar."},
  {"c": "«El dominio no debería saber nada de la base de datos»", "q": "Idea central de hexagonal/clean: el negocio no importa librerías de infraestructura."},
  {"c": "«¿Cuál es el bounded context?»", "q": "En qué parte del negocio estamos y con qué lenguaje. Base para partir en servicios."},
  {"c": "«Pongamos una capa anticorrupción»", "q": "ACL: un traductor para que el modelo de un sistema legado no contamine el tuyo."},
  {"c": "«YAGNI, no lo generalices todavía»", "q": "No añadas flexibilidad para casos que nadie ha pedido."}],
 "sipasa": [
  {"s": "Cambiar de MySQL a PostgreSQL obliga a tocar el 60 % del código", "m": ["¿El negocio usa SQL directamente?", "Introducir puertos (repositorios) y adaptadores", "Tests del dominio sin base de datos"], "c": "Dominio acoplado a la infraestructura. Hexagonal lo resuelve."},
  {"s": "La entidad «Cliente» tiene 80 campos y todos la tocan", "m": ["¿Qué contextos la usan? (ventas, facturación, soporte)", "Un modelo de cliente por bounded context", "Comunicar por eventos o IDs"], "c": "Modelo único gigante: hay que partir por contextos (DDD)."},
  {"s": "Para un CRUD de 3 tablas alguien propone DDD + CQRS + event sourcing", "m": ["¿Hay lógica de negocio compleja?", "¿Lo necesitamos hoy? (YAGNI)", "Coste de equipo y mantenimiento"], "c": "Sobreingeniería: la complejidad de la solución debe igualar la del problema."}],
 "trucos": [
  "SOLID: Single responsibility, Open/closed, Liskov, Interface segregation, Dependency inversion.",
  "Hexagonal en una frase: el negocio en el centro, todo lo demás es un enchufe.",
  "Agregado = lo que tiene que ser consistente en la misma transacción. Pequeño mejor que grande.",
  "DRY va de conocimiento duplicado, no de líneas parecidas. Duplicar un poco a veces desacopla.",
  "Lenguaje ubicuo: si negocio dice «póliza», el código dice Poliza, no InsuranceContractEntity."],
 "practica": [
  "Coge la app de ejemplo del lab y dibuja dónde irían puertos y adaptadores.",
  "Haz un Event Storming en papel de una tienda online: eventos naranjas («Pedido realizado»), comandos azules, agregados amarillos.",
  "Escribe el context map de la tienda: Catálogo, Pedidos, Pagos, Envíos."],
 "urls": ["https://alistair.cockburn.us/hexagonal-architecture/", "https://martinfowler.com/bliki/BoundedContext.html"]},

# ------------------------------------------------------------------ 4
{"n": 4, "titulo": "Estilos arquitectónicos: del monolito a los microservicios", "tiempo": "1 h 30", "peso": "Crítico",
 "frase": "No hay estilo mejor, hay estilos que encajan con tu problema y tu equipo. Empieza por un monolito modular bien hecho y separa servicios cuando tengas un motivo medible.",
 "flujo": [
  {"t": "Monolito", "d": "Una sola aplicación desplegable. Simple de desarrollar, probar y desplegar. El problema llega cuando crece sin orden: «big ball of mud»."},
  {"t": "Monolito modular", "d": "Un único despliegue, pero dividido en módulos con fronteras claras (por bounded context). Lo mejor de los dos mundos para la mayoría de empresas."},
  {"t": "SOA", "d": "Arquitectura orientada a servicios clásica: servicios grandes de empresa conectados por un ESB (bus) central. Precursora de los microservicios."},
  {"t": "Microservicios", "d": "Servicios pequeños, desplegables por separado, cada uno con SU base de datos y SU equipo. Escalan y evolucionan por separado, a cambio de red, consistencia eventual y operación compleja."},
  {"t": "Event-driven (orientada a eventos)", "d": "Los servicios publican eventos («PedidoCreado») y otros reaccionan. Desacoplamiento máximo; más difícil de seguir y depurar."},
  {"t": "Serverless", "d": "Funciones (Lambda) y servicios gestionados: no gestionas servidores, pagas por uso y escala solo. Ojo a arranques en frío, límites y vendor lock-in."},
  {"t": "CQRS y Event Sourcing", "d": "CQRS separa el modelo de escritura y el de lectura. Event Sourcing guarda la lista de eventos en vez del estado final. Potentes, pero solo donde hacen falta."},
  {"t": "Migrar: Strangler Fig", "d": "Para salir de un legado: pones una fachada delante y vas sustituyendo funcionalidades una a una hasta que el viejo sistema se puede apagar. Nunca el «big bang rewrite»."}],
 "niveles": [
  {"n": "Cero", "p": ["Diferenciar monolito y microservicios", "Saber qué es serverless", "Qué es una arquitectura orientada a eventos"]},
  {"n": "Junior", "p": ["Ventajas e inconvenientes de cada estilo", "Base de datos por servicio y por qué", "Explicar el patrón Strangler Fig"]},
  {"n": "Senior", "p": ["Decidir cuándo partir un monolito (y cuándo no)", "Evitar el monolito distribuido", "Coreografía vs orquestación"]},
  {"n": "Experto", "p": ["Diseñar plataformas event-driven con contratos de eventos", "CQRS/Event Sourcing con proyecciones y reconstrucción", "Topologías de equipos (Team Topologies) alineadas con la arquitectura"]}],
 "comandos": [
  {"c": "«Monolith first»", "q": "Empieza con un monolito y extrae servicios cuando conozcas bien el dominio (Martin Fowler)."},
  {"c": "«Eso es un monolito distribuido»", "q": "Microservicios que se despliegan juntos y se llaman en cadena: lo peor de ambos mundos."},
  {"c": "«Cada servicio es dueño de sus datos»", "q": "Database per service: nadie lee la tabla de otro servicio; se pide por API o evento."},
  {"c": "«Apliquemos un strangler»", "q": "Migrar el legado poco a poco detrás de una fachada en vez de reescribirlo todo de golpe."},
  {"c": "«¿Coreografía u orquestación?»", "q": "Cada servicio reacciona a eventos (coreografía) o uno central dirige el proceso (orquestación)."},
  {"c": "«Blast radius»", "q": "Radio de la explosión: a cuántas cosas afecta un fallo. Partir en servicios lo reduce."}],
 "sipasa": [
  {"s": "Una startup de 4 devs quiere empezar con 15 microservicios", "m": ["Tamaño del equipo vs número de servicios", "Coste de operar (CI/CD, observabilidad, red)", "Proponer monolito modular con fronteras claras"], "c": "Microservicios resuelven problemas de organización y escala que aún no tienen."},
  {"s": "Para desplegar el servicio de Pedidos hay que desplegar también Pagos y Stock", "m": ["¿Comparten base de datos o librería de modelos?", "¿Llamadas síncronas en cadena?", "Contratos versionados y eventos"], "c": "Monolito distribuido: acoplamiento de despliegue."},
  {"s": "Hay que modernizar un sistema de 15 años en COBOL/Java antiguo", "m": ["Fachada/API delante del legado", "Identificar una funcionalidad acotada para sacarla primero", "Capa anticorrupción y medir"], "c": "Strangler Fig: migración incremental, sin big bang."},
  {"s": "Una Lambda tarda 3 s la primera vez", "m": ["Cold start: tamaño del paquete y runtime", "Provisioned concurrency o SnapStart", "¿Es un caso para contenedor siempre encendido?"], "c": "Arranque en frío, el peaje de serverless."}],
 "trucos": [
  "Microservicios son una solución a un problema de organización tanto como técnico.",
  "Si dos servicios siempre se despliegan juntos, son un servicio.",
  "Serverless no significa sin servidores: significa que no son tu problema.",
  "Event sourcing: como el extracto del banco; el saldo se calcula sumando movimientos.",
  "La primera regla de los sistemas distribuidos: no distribuyas si no hace falta."],
 "practica": [
  "Dibuja la tienda del lab de 3 formas: monolito modular, microservicios y serverless. Escribe 3 pros y 3 contras de cada una.",
  "En terraform/localstack del lab hay SQS + Lambda: identifica qué parte es event-driven.",
  "Escribe un plan de Strangler Fig de 4 pasos para un ERP legado."],
 "urls": ["https://martinfowler.com/articles/microservices.html", "https://microservices.io/patterns/"]},

# ------------------------------------------------------------------ 5
{"n": 5, "titulo": "Integración: APIs, mensajería y sagas", "tiempo": "1 h 30", "peso": "Crítico",
 "frase": "Los servicios se hablan de dos formas: preguntando y esperando (síncrono: REST, gRPC) o dejando un mensaje y siguiendo (asíncrono: colas, eventos). Elegir bien es elegir cómo falla tu sistema.",
 "flujo": [
  {"t": "REST", "d": "Recursos con URLs y verbos HTTP (GET, POST, PUT, PATCH, DELETE), códigos de estado y JSON. El estándar de las APIs públicas. Se describe con OpenAPI."},
  {"t": "gRPC y GraphQL", "d": "gRPC: binario (Protobuf) sobre HTTP/2, muy rápido, ideal entre servicios internos. GraphQL: el cliente pide exactamente los campos que quiere; ideal para frontends variados."},
  {"t": "Mensajería: colas", "d": "Punto a punto: un productor deja mensajes y UN consumidor los procesa (SQS, RabbitMQ). Absorbe picos y desacopla en el tiempo."},
  {"t": "Pub/Sub y streaming", "d": "Un evento llega a muchos suscriptores (SNS, EventBridge). Kafka guarda los eventos en un log ordenado y se pueden releer."},
  {"t": "API Gateway", "d": "Puerta de entrada única: autenticación, rate limiting, enrutado, versionado. Kong o Amazon API Gateway. Puede incluir BFF (Backend for Frontend)."},
  {"t": "Fiabilidad de mensajes", "d": "Las entregas son «al menos una vez»: un mensaje puede llegar dos veces. Por eso los consumidores deben ser idempotentes. Lo que falla mucho va a una DLQ."},
  {"t": "Transacciones distribuidas: Saga", "d": "No hay transacción entre servicios. Una saga es una serie de pasos locales; si uno falla, se ejecutan compensaciones (reembolsar, liberar stock)."},
  {"t": "Outbox y contratos", "d": "Outbox: guardas el cambio y el evento en la misma transacción y otro proceso lo publica; así no se pierden eventos. Los contratos se versionan y se prueban (contract testing)."}],
 "niveles": [
  {"n": "Cero", "p": ["Verbos HTTP y códigos 200, 201, 400, 401, 403, 404, 500", "Diferencia entre síncrono y asíncrono", "Qué es una cola"]},
  {"n": "Junior", "p": ["Diseñar una API REST con buenos nombres y paginación", "Idempotencia y DLQ", "Cuándo REST, gRPC o GraphQL"]},
  {"n": "Senior", "p": ["Sagas (coreografía y orquestación) y compensaciones", "Patrón outbox", "Versionado de APIs y compatibilidad hacia atrás"]},
  {"n": "Experto", "p": ["Diseño de eventos y esquemas (Schema Registry, AsyncAPI)", "Exactly-once en la práctica: idempotencia + deduplicación", "Gobierno de APIs en una empresa (API-first, catálogo)"]}],
 "comandos": [
  {"c": "«Ese endpoint tiene que ser idempotente»", "q": "Llamarlo 2 veces da el mismo resultado que 1. Clave con reintentos: usar Idempotency-Key."},
  {"c": "«Desacoplémoslo con una cola»", "q": "El que envía no espera; el que procesa va a su ritmo. Absorbe picos."},
  {"c": "«At-least-once delivery»", "q": "El mensaje llegará al menos una vez (quizá dos). Diseña para duplicados."},
  {"c": "«¿Cuál es la compensación si falla el pago?»", "q": "En una saga, la acción que deshace los pasos anteriores."},
  {"c": "«API-first / contract-first»", "q": "Primero se diseña y acuerda el contrato (OpenAPI), luego se programa."},
  {"c": "«Breaking change»", "q": "Un cambio que rompe a los clientes actuales (quitar un campo). Requiere nueva versión."}],
 "sipasa": [
  {"s": "Los clientes se quejan de cobros duplicados", "m": ["¿Hay reintentos en el cliente o el gateway?", "¿El endpoint de pago es idempotente? (Idempotency-Key)", "¿El consumidor de la cola deduplica?"], "c": "Reintentos sin idempotencia."},
  {"s": "En Black Friday el servicio de emails tumba el checkout", "m": ["¿El checkout llama al email de forma síncrona?", "Mover el envío a una cola", "Timeouts y circuit breaker"], "c": "Dependencia síncrona innecesaria: lo no crítico, asíncrono."},
  {"s": "Un mensaje hace fallar al consumidor una y otra vez", "m": ["Mensaje veneno (poison message)", "Máximo de reintentos y DLQ", "Alarma sobre la DLQ"], "c": "Falta de DLQ: un mensaje malo bloquea la cola."},
  {"s": "Guardas el pedido pero a veces el evento PedidoCreado no sale", "m": ["¿Guardas y publicas en dos pasos separados?", "Patrón outbox", "CDC (Debezium) sobre la tabla outbox"], "c": "Problema de doble escritura (dual write)."}],
 "trucos": [
  "Síncrono = acoplamiento en el tiempo: si el otro está caído, tú también.",
  "POST no es idempotente; PUT y DELETE sí (deberían).",
  "Kafka no es una cola: es un log. Los mensajes no se borran al leerlos.",
  "Toda cola necesita su DLQ y toda DLQ su alarma.",
  "401 = no sé quién eres; 403 = sé quién eres y no puedes."],
 "practica": [
  "Diseña la API REST de pedidos: rutas, verbos, códigos de respuesta, paginación. Escríbela en OpenAPI.",
  "En el lab (terraform/localstack) mira el módulo cola_con_dlq: ¿cuántos reintentos antes de la DLQ?",
  "Dibuja una saga de pedido: reservar stock → cobrar → enviar, con sus compensaciones."],
 "urls": ["https://microservices.io/patterns/data/saga.html", "https://www.asyncapi.com/", "https://spec.openapis.org/oas/latest.html"]},

# ------------------------------------------------------------------ 6
{"n": 6, "titulo": "Datos: SQL, NoSQL, CAP y cachés", "tiempo": "1 h 30", "peso": "Crítico",
 "frase": "Los datos sobreviven a las aplicaciones. Elige el almacén según cómo se LEEN y ESCRIBEN los datos, y decide conscientemente cuánta consistencia necesitas.",
 "flujo": [
  {"t": "Relacional (SQL)", "d": "Tablas, relaciones, JOINs y transacciones ACID. PostgreSQL, MySQL, Aurora. La opción por defecto cuando dudas."},
  {"t": "NoSQL", "d": "Documentales (MongoDB, DynamoDB), clave-valor (Redis), columnares anchas (Cassandra), grafos (Neo4j). Escalan horizontalmente pero exigen pensar en los patrones de acceso desde el principio."},
  {"t": "ACID vs BASE", "d": "ACID: atomicidad, consistencia, aislamiento, durabilidad. BASE: disponible, estado blando, consistencia eventual. Fiabilidad estricta frente a escala y disponibilidad."},
  {"t": "Teorema CAP", "d": "Ante una partición de red, un sistema distribuido elige entre Consistencia (todos ven lo mismo) y Disponibilidad (siempre responde). PACELC añade: sin partición, latencia vs consistencia."},
  {"t": "Réplicas", "d": "Copias de la base de datos. Réplicas de lectura para repartir consultas; réplica en otra AZ para alta disponibilidad. Retraso de replicación = lecturas algo antiguas."},
  {"t": "Particionado (sharding)", "d": "Partir los datos entre varias máquinas por una clave (cliente, región). Escala escrituras; elegir mal la clave crea particiones calientes."},
  {"t": "Caché", "d": "Guardar en memoria (Redis, CDN) lo que se lee mucho. Cache-aside, write-through, TTL. Lo difícil: invalidar."},
  {"t": "Analítica", "d": "OLTP (operaciones del día a día) vs OLAP (análisis). Data warehouse (Redshift, BigQuery, Snowflake), data lake (S3), lakehouse, ETL/ELT y CDC para mover datos."}],
 "niveles": [
  {"n": "Cero", "p": ["SQL vs NoSQL con ejemplos", "Qué es una transacción", "Qué es una caché"]},
  {"n": "Junior", "p": ["ACID y BASE", "Explicar CAP sin equivocarse", "Índices y por qué aceleran las consultas"]},
  {"n": "Senior", "p": ["Elegir almacén según patrones de acceso", "Réplicas, sharding y particiones calientes", "Estrategias de caché e invalidación"]},
  {"n": "Experto", "p": ["Persistencia políglota con consistencia eventual controlada", "Diseño single-table en DynamoDB", "Arquitecturas de datos: data mesh, lakehouse, CDC"]}],
 "comandos": [
  {"c": "«¿Cuáles son los patrones de acceso?»", "q": "Qué consultas se harán y con qué frecuencia. Decide el modelo, sobre todo en NoSQL."},
  {"c": "«Aquí nos vale consistencia eventual»", "q": "Se acepta que durante unos segundos no todos vean el último dato (ej.: likes)."},
  {"c": "«Eso es una partición caliente»", "q": "Hot partition: una clave recibe casi todo el tráfico y satura un nodo."},
  {"c": "«Hay dos problemas difíciles: invalidar cachés y poner nombres»", "q": "Chiste clásico (Phil Karlton). Lo dirás y la gente sonreirá."},
  {"c": "«Lectura desde réplica, escritura en primaria»", "q": "Separar lecturas y escrituras para escalar la base de datos."},
  {"c": "«Source of truth»", "q": "Qué sistema tiene el dato bueno. El resto son copias o cachés."}],
 "sipasa": [
  {"s": "La base de datos va al 95 % de CPU con consultas de lectura", "m": ["Consultas lentas e índices (EXPLAIN)", "Caché para lo más leído", "Réplicas de lectura"], "c": "Lecturas sin índice o sin caché."},
  {"s": "Un usuario cambia su nombre y al recargar ve el antiguo", "m": ["¿Lee de una réplica con retraso?", "¿Caché sin invalidar?", "Read-your-writes: leer de primaria tras escribir"], "c": "Consistencia eventual mal gestionada."},
  {"s": "Una tabla DynamoDB devuelve throttling solo con un cliente grande", "m": ["Clave de partición", "Distribución del tráfico por clave", "Write sharding (añadir sufijo a la clave)"], "c": "Partición caliente."},
  {"s": "Negocio quiere informes pesados sobre la base de datos de producción", "m": ["Separar OLTP y OLAP", "Réplica o CDC a un data warehouse", "ETL nocturno"], "c": "Mezclar analítica con operación degrada el servicio."}],
 "trucos": [
  "Si dudas, PostgreSQL.",
  "CAP: con red rota, o respondes (A) o respondes bien (C). Las dos, no.",
  "Una caché sin TTL es un bug que aún no ha ocurrido.",
  "En NoSQL modelas para las consultas; en SQL modelas los datos y luego consultas.",
  "RPO pregunta cuántos datos puedes perder; las réplicas y los backups son la respuesta."],
 "practica": [
  "Diseña el modelo ER de la tienda (clientes, pedidos, líneas, productos) y luego la versión DynamoDB single-table.",
  "En el lab (localstack) hay DynamoDB: ¿cuál es la clave de partición? ¿Sería caliente?",
  "Escribe la estrategia de caché para el catálogo de productos (qué, dónde, TTL, invalidación)."],
 "urls": ["https://martin.kleppmann.com/", "https://aws.amazon.com/nosql/"]},

# ------------------------------------------------------------------ 7
{"n": 7, "titulo": "Escalabilidad, rendimiento y resiliencia", "tiempo": "1 h 30", "peso": "Crítico",
 "frase": "Diseña para que falle: todo se rompe tarde o temprano. Un buen sistema escala horizontalmente, aísla fallos y se recupera solo antes de que el usuario lo note.",
 "flujo": [
  {"t": "Escalar vertical vs horizontal", "d": "Vertical (scale up): máquina más grande, sencillo pero con techo. Horizontal (scale out): más máquinas iguales detrás de un balanceador. Exige servicios sin estado (stateless)."},
  {"t": "Balanceo y autoescalado", "d": "El balanceador reparte tráfico y quita instancias enfermas (health checks). El autoescalado añade o quita instancias según CPU, peticiones o cola."},
  {"t": "Latencia y throughput", "d": "Latencia: cuánto tarda una petición (mira p95/p99, no la media). Throughput: cuántas por segundo. Haz estimaciones de capacidad (back-of-the-envelope)."},
  {"t": "CDN y caché en el borde", "d": "Contenido estático (y a veces dinámico) servido cerca del usuario (CloudFront). Menos latencia y menos carga en el origen."},
  {"t": "Patrones de resiliencia", "d": "Timeouts siempre; reintentos con backoff exponencial y jitter; circuit breaker para dejar de llamar a lo que falla; bulkhead para aislar recursos; rate limiting para protegerte."},
  {"t": "Degradación elegante", "d": "Si falla lo secundario, sigue lo principal: sin recomendaciones, la tienda vende igual. Fallbacks y feature flags."},
  {"t": "Alta disponibilidad", "d": "Sin punto único de fallo (SPOF): varias instancias en varias zonas de disponibilidad (multi-AZ). Disponibilidad 99,9 % = 8,7 h caído al año; 99,99 % = 52 min."},
  {"t": "Recuperación ante desastres", "d": "RTO (cuánto tardas en volver) y RPO (cuántos datos pierdes). Estrategias de menos a más caro: backup & restore, pilot light, warm standby, multi-región activo-activo."}],
 "niveles": [
  {"n": "Cero", "p": ["Vertical vs horizontal", "Qué hace un balanceador", "Qué es un SPOF"]},
  {"n": "Junior", "p": ["Stateless y dónde guardar la sesión", "Timeouts, reintentos y circuit breaker", "Calcular minutos de caída de un SLA"]},
  {"n": "Senior", "p": ["Estimaciones de capacidad (QPS, almacenamiento, ancho de banda)", "Elegir estrategia de DR según RTO/RPO y coste", "Pruebas de carga y percentiles"]},
  {"n": "Experto", "p": ["Chaos engineering y game days", "Arquitectura basada en celdas (cell-based) y shuffle sharding", "Multi-región activo-activo con resolución de conflictos"]}],
 "comandos": [
  {"c": "«¿Cuál es el p99?»", "q": "La latencia del 1 % de peticiones más lentas. La media engaña."},
  {"c": "«Eso es un SPOF»", "q": "Single Point of Failure: si se cae, cae todo. Hay que duplicarlo."},
  {"c": "«Reintentos con backoff exponencial y jitter»", "q": "Esperar 1 s, 2 s, 4 s… con un poco de aleatoriedad para no atacar todos a la vez."},
  {"c": "«Abramos el circuit breaker»", "q": "Dejar de llamar a un servicio que falla y responder con un fallback, para no hundirlo más."},
  {"c": "«Hagamos un cálculo servilleta»", "q": "Back-of-the-envelope: 1 M usuarios × 10 peticiones/día ≈ 116 peticiones/s de media."},
  {"c": "«¿Qué RTO y RPO pide negocio?»", "q": "Tiempo de recuperación y pérdida de datos aceptables. Deciden la estrategia de DR y su precio."}],
 "sipasa": [
  {"s": "Al escalar a 4 instancias, los usuarios pierden la sesión", "m": ["¿La sesión está en memoria de la instancia?", "Moverla a Redis/DynamoDB o usar tokens", "Sticky sessions solo como parche"], "c": "Servicio con estado: impide escalar horizontalmente."},
  {"s": "Un servicio lento hace caer a todos los que lo llaman", "m": ["Timeouts en los clientes", "Circuit breaker y bulkhead", "¿Reintentos que multiplican la carga?"], "c": "Fallo en cascada."},
  {"s": "Tras una caída, al volver el servicio se cae otra vez", "m": ["Todos los clientes reintentan a la vez (thundering herd)", "Backoff con jitter", "Arranque gradual y rate limiting"], "c": "Estampida de reintentos."},
  {"s": "Negocio pide «cero pérdida de datos y cero caída» con presupuesto mínimo", "m": ["Traducir a RTO/RPO en minutos", "Precio de cada estrategia de DR", "Negociar: ¿qué cuesta 1 hora caídos?"], "c": "Requisito no funcional irreal: se negocia con números."}],
 "trucos": [
  "Cada 9 extra de disponibilidad cuesta aproximadamente 10 veces más.",
  "Sin timeout no hay resiliencia: el valor por defecto suele ser infinito.",
  "Escalar horizontalmente empieza por quitar el estado de las instancias.",
  "Un día tiene ~86 400 s: para pasar de peticiones/día a por segundo divide entre 100 000 y ya tienes la idea.",
  "Pilot light: la luz del piloto de la caldera; lo mínimo encendido para arrancar rápido."],
 "practica": [
  "En terraform/aws del lab: ALB + ASG multi-AZ. Dibuja qué pasa si se cae una AZ.",
  "Calcula: 2 M usuarios al día, 20 peticiones cada uno, pico ×3. ¿Cuántas peticiones/s en el pico?",
  "Escribe el plan de DR de la tienda con RTO 1 h y RPO 5 min. ¿Qué estrategia eliges?"],
 "urls": ["https://sre.google/sre-book/table-of-contents/", "https://aws.amazon.com/builders-library/"]},

# ------------------------------------------------------------------ 8
{"n": 8, "titulo": "Arquitectura cloud: AWS Well-Architected", "tiempo": "1 h 30", "peso": "Crítico",
 "frase": "En la nube, la arquitectura también es coste: cada caja del diagrama tiene precio por hora. Well-Architected te da 6 pilares para revisar cualquier diseño.",
 "flujo": [
  {"t": "Los 6 pilares", "d": "Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, optimización de costes y sostenibilidad. Una revisión Well-Architected recorre preguntas de cada uno."},
  {"t": "Regiones y zonas", "d": "Una región (eu-west-1, Irlanda) tiene varias zonas de disponibilidad (AZ), centros de datos separados. Diseña multi-AZ siempre; multi-región si el negocio lo pide."},
  {"t": "Red", "d": "VPC con subredes públicas (balanceador) y privadas (apps, BD). Security groups como cortafuegos. NAT, endpoints privados y, entre VPCs, peering o Transit Gateway."},
  {"t": "Cómputo", "d": "EC2 (máquinas), contenedores (ECS, EKS, Fargate) o serverless (Lambda). De más control a menos operación."},
  {"t": "Servicios gestionados", "d": "RDS/Aurora, DynamoDB, S3, SQS, SNS, EventBridge, ElastiCache. Usar gestionados reduce trabajo operativo: «no hagas trabajo que no te diferencia»."},
  {"t": "Landing zone y multi-cuenta", "d": "Una cuenta AWS por entorno y equipo, gobernadas con AWS Organizations, Control Tower y SCPs. Aísla fallos, permisos y costes."},
  {"t": "Infraestructura como código", "d": "Terraform o CloudFormation/CDK: la arquitectura se versiona, se revisa en PR y se reproduce. Tu lab de Terraform es exactamente esto."},
  {"t": "FinOps", "d": "Etiquetas, presupuestos, rightsizing, Savings Plans, Spot, apagar lo que no se usa. El arquitecto estima el coste ANTES de construir."}],
 "niveles": [
  {"n": "Cero", "p": ["Nombrar los 6 pilares", "Región vs zona de disponibilidad", "IaaS, PaaS, SaaS"]},
  {"n": "Junior", "p": ["Dibujar una arquitectura web típica de 3 capas en AWS", "Cuándo EC2, contenedores o Lambda", "Responsabilidad compartida"]},
  {"n": "Senior", "p": ["Hacer una revisión Well-Architected", "Diseñar landing zone multi-cuenta", "Estimar costes con la calculadora de AWS"]},
  {"n": "Experto", "p": ["Estrategias de migración (las 7 R)", "Arquitecturas híbridas y multi-nube con criterio", "Plataformas internas (platform engineering) sobre la nube"]}],
 "comandos": [
  {"c": "«Pasémosle el Well-Architected»", "q": "Revisar el diseño con las preguntas de los 6 pilares."},
  {"c": "«Undifferentiated heavy lifting»", "q": "Trabajo pesado que no te diferencia (parchear BDs): mejor delegarlo en un servicio gestionado."},
  {"c": "«¿Es lift-and-shift o refactor?»", "q": "Migrar tal cual (rehost) o rediseñar para la nube. Parte de las 7 R de migración."},
  {"c": "«Vendor lock-in»", "q": "Dependencia de un proveedor. Se acepta a cambio de velocidad; se mitiga con capas de abstracción donde importa."},
  {"c": "«Shared responsibility model»", "q": "AWS asegura la nube; tú aseguras lo que pones en la nube (datos, IAM, parches de tu SO)."},
  {"c": "«Pets vs cattle»", "q": "Servidores mascota (con nombre, cuidados a mano) vs ganado (iguales, reemplazables). En la nube, ganado."}],
 "sipasa": [
  {"s": "La factura de AWS se duplica de un mes a otro", "m": ["Cost Explorer por etiqueta y servicio", "NAT Gateway, transferencia de datos, instancias olvidadas", "Presupuestos y detección de anomalías"], "c": "Falta de visibilidad de costes (FinOps)."},
  {"s": "Toda la empresa trabaja en una única cuenta de AWS", "m": ["Separar cuentas por entorno (dev/pre/pro)", "AWS Organizations + SCPs", "Cuenta de seguridad y de logs centralizados"], "c": "Sin landing zone: fallos, permisos y costes mezclados."},
  {"s": "Hay que migrar 200 aplicaciones a la nube en un año", "m": ["Inventario y clasificar con las 7 R", "Rehost lo simple, refactor lo estratégico, retirar lo que no se usa", "Oleadas de migración"], "c": "Migración por carteras, no app a app sin plan."}],
 "trucos": [
  "Pilares: «Oye, Seguro Funciona Rápido, Cuesta poco y es Sostenible» (Operaciones, Seguridad, Fiabilidad, Rendimiento, Coste, Sostenibilidad).",
  "Las 7 R: Retire, Retain, Rehost, Relocate, Repurchase, Replatform, Refactor.",
  "NAT Gateway: el gasto silencioso favorito de AWS (~32 $/mes cada uno más tráfico).",
  "Multi-AZ es para fallos de centro de datos; multi-región para desastres o latencia global.",
  "Etiqueta TODO desde el día uno: Proyecto, Entorno, Equipo."],
 "practica": [
  "Revisa tu lab terraform/aws con los 6 pilares: anota un punto fuerte y uno débil por pilar.",
  "Dibuja la arquitectura de terraform/aws del lab (VPC, subredes, ALB, ASG) como diagrama de despliegue.",
  "Usa la AWS Pricing Calculator para estimar la tienda: ALB, 2 EC2, RDS multi-AZ."],
 "urls": ["https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html", "https://aws.amazon.com/architecture/"]},

# ------------------------------------------------------------------ 9
{"n": 9, "titulo": "Seguridad, observabilidad y arquitectura evolutiva", "tiempo": "1 h 15", "peso": "Importante",
 "frase": "La seguridad y la observabilidad no se añaden al final: se diseñan. Y como el sistema va a cambiar, la arquitectura debe ser fácil de cambiar.",
 "flujo": [
  {"t": "Security by design", "d": "Mínimo privilegio, defensa en profundidad (varias capas), cifrado en tránsito (TLS) y en reposo (KMS), secretos fuera del código (Secrets Manager, Vault)."},
  {"t": "Zero Trust", "d": "No confiar por estar «dentro de la red». Cada petición se autentica y autoriza. Entre servicios: mTLS o tokens."},
  {"t": "Identidad: OAuth 2.0, OIDC y JWT", "d": "OAuth 2.0 autoriza (da permisos a una app). OpenID Connect añade autenticación (quién eres). JWT es el formato del token firmado que viaja en cada petición."},
  {"t": "Threat modeling (STRIDE)", "d": "Revisar el diagrama buscando amenazas: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. Antes de programar."},
  {"t": "Observabilidad", "d": "Métricas, logs y trazas (los 3 pilares), con OpenTelemetry. Trazas distribuidas con un trace ID que cruza todos los servicios. SLI/SLO/SLA para medir lo que importa."},
  {"t": "Arquitectura evolutiva", "d": "Diseñar para el cambio: decisiones reversibles, módulos sustituibles, despliegues pequeños. Fitness functions: tests automáticos que comprueban reglas de arquitectura."},
  {"t": "Deuda técnica", "d": "Atajos que hay que pagar con intereses. Se registra, se prioriza con negocio y se paga poco a poco (regla del boy scout)."},
  {"t": "Gobernanza ligera", "d": "Principios, plantillas (golden paths), revisiones de diseño (RFC), radar tecnológico. Guardarraíles en vez de puertas: los equipos van rápido dentro de límites seguros."}],
 "niveles": [
  {"n": "Cero", "p": ["Autenticación vs autorización", "Qué es el mínimo privilegio", "Métricas, logs y trazas"]},
  {"n": "Junior", "p": ["Flujo OAuth 2.0 authorization code con PKCE", "Qué contiene un JWT y por qué no se mete nada secreto", "SLI, SLO, SLA y error budget"]},
  {"n": "Senior", "p": ["Hacer un threat model STRIDE de un diagrama", "Diseñar trazabilidad de extremo a extremo", "Escribir fitness functions (ArchUnit, reglas en CI)"]},
  {"n": "Experto", "p": ["Zero Trust en toda la organización", "Programa de deuda técnica con negocio", "Radar tecnológico y proceso de RFC para muchos equipos"]}],
 "comandos": [
  {"c": "«Least privilege»", "q": "Mínimo privilegio: cada identidad solo con los permisos imprescindibles."},
  {"c": "«Defensa en profundidad»", "q": "Varias capas de seguridad: si una falla, la siguiente para el ataque."},
  {"c": "«Hagamos un threat model antes de seguir»", "q": "Revisar el diseño buscando amenazas con STRIDE."},
  {"c": "«¿Tenemos trazas distribuidas?»", "q": "Poder seguir una petición por todos los servicios con un trace ID."},
  {"c": "«Estamos quemando el error budget»", "q": "Gastando el margen de fallos que permite el SLO: toca frenar features y estabilizar."},
  {"c": "«Eso es deuda técnica consciente»", "q": "Atajo elegido a propósito, documentado y con plan para pagarlo."}],
 "sipasa": [
  {"s": "Encuentran una clave de AWS en un repositorio de GitHub", "m": ["Revocar y rotar la clave YA", "Revisar CloudTrail: ¿se usó?", "Secretos en Secrets Manager + escáner de secretos en CI + OIDC en vez de claves"], "c": "Secretos en el código."},
  {"s": "Una petición tarda 8 s y nadie sabe en qué servicio", "m": ["Trazas distribuidas (Jaeger, X-Ray, Datadog APM)", "Propagar el trace ID entre servicios", "Logs con correlation ID"], "c": "Falta de observabilidad distribuida."},
  {"s": "Cada equipo usa un lenguaje, una BD y un CI distinto", "m": ["Radar tecnológico", "Golden paths y plantillas", "Principios y ADRs compartidos"], "c": "Sin gobernanza: libertad sin guardarraíles."}],
 "trucos": [
  "Autenticación = ¿quién eres? Autorización = ¿qué puedes hacer?",
  "Un JWT está firmado, no cifrado: cualquiera puede leerlo.",
  "STRIDE: Suplantación, Manipulación, Repudio, Fuga de información, Denegación de servicio, Elevación de privilegios.",
  "Monitorizar te dice QUE algo falla; observabilidad te deja preguntar POR QUÉ.",
  "Fitness function: un test que falla si alguien rompe una regla de arquitectura."],
 "practica": [
  "Haz un STRIDE del diagrama de contenedores de la tienda: una amenaza por letra.",
  "En el lab (local/) busca una traza en Jaeger y sigue la petición por los servicios.",
  "Define 2 SLOs para la tienda (disponibilidad y latencia) y su error budget mensual."],
 "urls": ["https://owasp.org/www-project-top-ten/", "https://opentelemetry.io/docs/", "https://www.thoughtworks.com/radar"]},

# ------------------------------------------------------------------ 10
{"n": 10, "titulo": "Entrevista de diseño de sistemas y cómo hablar como arquitecto", "tiempo": "1 h", "peso": "Crítico",
 "frase": "En una entrevista de arquitectura no buscan la respuesta perfecta: buscan cómo piensas. Pregunta, estima, dibuja simple, profundiza donde duele y di en voz alta tus trade-offs.",
 "flujo": [
  {"t": "1. Aclarar requisitos (5 min)", "d": "Funcionales (qué hace) y no funcionales (usuarios, latencia, disponibilidad, consistencia). Acota: «me centro en publicar y leer, dejo fuera los pagos»."},
  {"t": "2. Estimar (5 min)", "d": "Usuarios activos, peticiones/s, lectura vs escritura, almacenamiento en 5 años, ancho de banda. Números redondos, en voz alta."},
  {"t": "3. API y modelo de datos (5 min)", "d": "Endpoints principales (POST /urls, GET /{codigo}) y las entidades. Esto aterriza el problema."},
  {"t": "4. Diseño de alto nivel (10 min)", "d": "Cliente → CDN → balanceador → servicios → caché → BD → cola → workers. Cajas grandes, flujo de una petición de punta a punta."},
  {"t": "5. Profundizar (15 min)", "d": "En lo crítico de ESTE sistema: generar IDs únicos, el feed, la búsqueda, el particionado. El entrevistador suele guiarte; síguele."},
  {"t": "6. Cuellos de botella y fallos", "d": "¿Qué pasa si se cae la BD? ¿Y con 10 veces más tráfico? SPOFs, hot spots, caché, réplicas, colas, monitorización."},
  {"t": "7. Resumir y trade-offs", "d": "Cierra en 1 minuto: qué has diseñado, qué decisiones tomaste, qué sacrificaste y qué harías con más tiempo."},
  {"t": "Tus historias (STAR)", "d": "Para las preguntas de experiencia: Situación, Tarea, Acción, Resultado. Con números: «reduje el coste un 30 %», «bajamos el p99 de 2 s a 300 ms»."}],
 "niveles": [
  {"n": "Cero", "p": ["Conocer los 7 pasos del método", "Saber dibujar una arquitectura web básica", "Preparar 3 historias STAR"]},
  {"n": "Junior", "p": ["Diseñar un acortador de URLs completo", "Hacer estimaciones en voz alta sin bloquearte", "Usar la jerga con naturalidad (trade-off, SPOF, p99, idempotente)"]},
  {"n": "Senior", "p": ["Diseñar un feed, un chat o un sistema de reservas", "Defender decisiones con alternativas descartadas", "Liderar la conversación sin perder al entrevistador"]},
  {"n": "Experto", "p": ["Sistemas globales: multi-región, consistencia, coste", "Conectar decisiones técnicas con impacto de negocio", "Contar cómo influyes en equipos sin autoridad formal"]}],
 "comandos": [
  {"c": "Historia 1 · Infraestructura como código", "q": "Situación: entornos creados a mano. Acción: lo pasé a Terraform con módulos, estado remoto y plan en cada PR. Resultado: entornos reproducibles en minutos (tu lab terraform-aws-app)."},
  {"c": "Historia 2 · Alta disponibilidad y coste", "q": "Diseñé una VPC multi-AZ con ALB y autoescalado, presupuestos y alertas de coste. Decidí no usar NAT Gateway en el lab: trade-off entre coste y aislamiento."},
  {"c": "Historia 3 · Desacoplar con colas", "q": "Un proceso síncrono saturaba la API: lo moví a SQS + Lambda con DLQ y consumidores idempotentes. La API dejó de caer en los picos."},
  {"c": "Historia 4 · Observabilidad", "q": "Montamos métricas, logs y trazas con OpenTelemetry, Grafana y Jaeger: pasamos de «no sé qué falla» a encontrar la causa en minutos."},
  {"c": "Historia 5 · Una decisión que salió mal", "q": "Cuenta un error real, qué aprendiste y qué cambiaste (por ejemplo, empezar a escribir ADRs). Demuestra madurez."},
  {"c": "Frase de cierre", "q": "«Con más tiempo añadiría X; lo dejé fuera porque el requisito principal era Y». Muestra que priorizas."}],
 "sipasa": [
  {"s": "Te piden «diseña Twitter» y te quedas en blanco", "m": ["Respira y pregunta requisitos", "Acota: publicar tuit, timeline, seguir", "Sigue los 7 pasos aunque sea en simple"], "c": "Saltar al diseño sin método. El método te salva."},
  {"s": "El entrevistador dice «¿y si hay 100 veces más tráfico?»", "m": ["¿Qué pieza se satura primero?", "Caché, réplicas, sharding, colas, CDN", "Di el trade-off de cada medida"], "c": "Te está pidiendo cuellos de botella y escalado horizontal."},
  {"s": "Te preguntan algo que no sabes", "m": ["Decirlo con honestidad", "Razonar en voz alta desde principios", "Relacionarlo con algo que sí sabes"], "c": "Inventar se nota; razonar puntúa."},
  {"s": "«Háblame de una discusión técnica con otro equipo»", "m": ["Historia STAR", "Cómo usaste datos y trade-offs", "Cómo quedó documentado (ADR) y la relación después"], "c": "Buscan influencia y comunicación, no tener razón."}],
 "trucos": [
  "Habla mientras dibujas: el silencio largo puntúa como bloqueo.",
  "Escribe los requisitos y números en una esquina de la pizarra y vuelve a ellos.",
  "Nombra al menos 2 alternativas antes de elegir.",
  "Para «dar el pego»: usa la jerga solo cuando sepas explicarla con un ejemplo.",
  "Termina siempre con: qué sacrificaste y qué mejorarías."],
 "practica": [
  "Diseña en 45 min con cronómetro: acortador de URLs, siguiendo los 7 pasos.",
  "Graba en el móvil tus 5 historias STAR, 2 minutos cada una.",
  "Explica a alguien (o a la cámara) el diagrama de tu lab sin mirar notas."],
 "urls": ["https://github.com/donnemartin/system-design-primer", "https://bytebytego.com/"]},
# ------------------------------------------------------------------ 11
{"n": 11, "titulo": "Travel tech: arquitectura de una cadena hotelera", "tiempo": "1 h 15", "peso": "Crítico", "color": "#0a8f8a",
 "frase": "Una cadena hotelera vende las mismas habitaciones por muchos canales a la vez. El reto de arquitectura es que disponibilidad, precios e inventario (ARI) estén sincronizados en todos, sin overbooking y aguantando picos de búsqueda.",
 "flujo": [
  {"t": "PMS: el hotel por dentro", "d": "Property Management System: check-in, check-out, habitaciones, facturas del huésped. Uno por hotel (Opera, propio…). Es la verdad de lo que pasa en el hotel."},
  {"t": "CRS: el inventario central", "d": "Central Reservation System: tiene el inventario y las tarifas de TODOS los hoteles de la cadena y recibe todas las reservas. Es el corazón de la distribución."},
  {"t": "Motor de reservas (web y app)", "d": "Booking engine: la web y la app de la cadena (canal directo, el más rentable). Muchísimas búsquedas por cada reserva (look-to-book alto): caché obligatoria."},
  {"t": "Channel manager", "d": "Reparte ARI (disponibilidad, tarifas e inventario) a las OTAs (Booking, Expedia) y recibe sus reservas. Una actualización de precio tiene que llegar a todos los canales en segundos."},
  {"t": "GDS, touroperadores y bancos de camas", "d": "GDS (Amadeus, Sabre, Travelport) para agencias de viaje; touroperadores con cupos (allotments) y bancos de camas (Hotelbeds). Integraciones B2B, muchas en XML (estándar OpenTravel/OTA) y SOAP."},
  {"t": "Revenue management", "d": "El RMS decide el precio de cada habitación y día según demanda, ocupación y competencia. Sus decisiones se publican como cambios de tarifa al CRS y de ahí a todos los canales."},
  {"t": "Pagos, fidelización y CRM", "d": "Pasarela de pago con tokenización (PCI-DSS: no guardes tarjetas), programa de fidelización (puntos, nivel del cliente) y CRM con el perfil único del huésped (RGPD)."},
  {"t": "Datos y operación", "d": "Data warehouse para ocupación, ADR y RevPAR; calidad de datos maestros (hoteles, habitaciones, códigos de cada canal); observabilidad de integraciones y alertas si un canal deja de recibir ARI."}],
 "niveles": [
  {"n": "Cero", "p": ["Qué es PMS, CRS, booking engine, channel manager y GDS", "Qué es una OTA y un touroperador", "Qué significa ARI"]},
  {"n": "Junior", "p": ["Dibujar el C4 de contexto de una cadena hotelera", "Explicar overbooking, cupo (allotment) y paridad de tarifas", "Métricas: ocupación, ADR, RevPAR"]},
  {"n": "Senior", "p": ["Diseñar la publicación de ARI event-driven a todos los canales", "Evitar el overbooking con concurrencia en el inventario", "Caché de disponibilidad con look-to-book alto"]},
  {"n": "Experto", "p": ["Modernizar un CRS o PMS legado con Strangler Fig", "Plataforma de integración B2B (XML/SOAP, REST, eventos) con contratos", "Arquitectura de datos del huésped: perfil único, consentimientos RGPD, fidelización"]}],
 "comandos": [
  {"c": "«Hay que empujar ARI a todos los canales»", "q": "Publicar disponibilidad, tarifas e inventario (Availability, Rates, Inventory) a OTAs, GDS y web."},
  {"c": "«El look-to-book es de 1000 a 1»", "q": "Por cada reserva hay miles de búsquedas: la disponibilidad se sirve desde caché, no desde el CRS."},
  {"c": "«Cuidado con el overbooking»", "q": "Vender más habitaciones de las que hay. Se evita con un inventario central y actualizaciones rápidas."},
  {"c": "«Eso va por el channel manager»", "q": "Toda la conexión con OTAs pasa por esa pieza; no se integra OTA a OTA."},
  {"c": "«Mensajes OTA (OpenTravel)»", "q": "Estándar XML del sector: OTA_HotelAvailRQ (buscar), OTA_HotelResNotifRQ (notificar reserva)…"},
  {"c": "«Paridad de tarifas»", "q": "Mismo precio en todos los canales para la misma habitación y condiciones."}],
 "sipasa": [
  {"s": "Llega una reserva de Booking de una habitación que ya no estaba libre", "m": ["¿Cuánto tarda el ARI en llegar al channel manager?", "¿El inventario se descuenta en el CRS de forma atómica?", "Eventos de cambio de inventario + reintentos + alerta de retraso"], "c": "Overbooking por ARI desactualizado: sincronización lenta o fallida."},
  {"s": "Lanzáis una oferta de Black Friday y la web de reservas se cae", "m": ["¿Cada búsqueda consulta el CRS?", "Caché de disponibilidad y precios con TTL corto", "Autoescalado, CDN y rate limiting a bots"], "c": "Look-to-book altísimo sin caché: las búsquedas tumban el núcleo."},
  {"s": "Hay que cambiar el PMS de 400 hoteles", "m": ["Capa anticorrupción: un modelo de reserva propio", "Migrar por oleadas (hotel a hotel)", "Strangler Fig y doble escritura temporal con reconciliación"], "c": "Migración incremental con fronteras claras, nunca big bang en temporada alta."},
  {"s": "El mismo cliente aparece 5 veces con datos distintos", "m": ["Datos maestros del huésped (MDM)", "Reglas de deduplicación (email, documento)", "Perfil único con consentimientos RGPD"], "c": "Mala calidad de datos: afecta a fidelización, marketing y legal."}],
 "trucos": [
  "PMS = el hotel; CRS = la cadena; channel manager = el mundo de fuera.",
  "ARI: Availability, Rates, Inventory. Si te lo preguntan, dilo así.",
  "RevPAR = ingresos por habitación disponible = ocupación × ADR.",
  "Los hoteles aún viven mucho en XML/SOAP (OpenTravel): no lo desprecies, ponle una capa anticorrupción.",
  "En reservas, la consistencia del inventario es sagrada; en búsquedas, se acepta consistencia eventual."],
 "practica": [
  "Dibuja el C4 de contexto de una cadena: huésped, web, CRS, PMS, channel manager, OTAs, GDS, pasarela de pago, CRM.",
  "Diseña el flujo de una reserva desde Booking hasta el PMS del hotel con un diagrama de secuencia.",
  "Escribe un ADR: «Publicamos ARI por eventos en vez de por lotes nocturnos»."],
 "urls": ["https://opentravel.org/", "https://www.hospitalitynet.org/"]},
{"n": 12, "titulo": "Live de HLD: diseño de alto nivel en directo", "tiempo": "2 h", "peso": "Crítico", "color": "#c2410c",
 "frase": "Un HLD (High-Level Design) es el diseño de alto nivel de una solución: qué piezas hay, cómo se hablan, dónde viven los datos y cómo se cumplen los requisitos no funcionales. En una validación técnica «live» te dan un caso y lo diseñas en directo, en 45-60 minutos, pensando en voz alta.",
 "flujo": [
  {"t": "1. Aclarar el problema (5 min)", "d": "Preguntas antes de dibujar: quién lo usa, qué tiene que hacer, cuánto volumen, qué sistemas existen ya, qué restricciones (cloud, presupuesto, plazos, legal). Apuntas supuestos y lo que queda fuera de alcance."},
  {"t": "2. Requisitos no funcionales (5 min)", "d": "Disponibilidad, latencia, escala, seguridad, RGPD/PCI, coste, RTO/RPO. Con números: «99,9 %, p95 < 500 ms, picos x10 en campañas»."},
  {"t": "3. Contexto: la caja negra (5 min)", "d": "Diagrama C4 de contexto: usuarios, tu sistema y los sistemas externos (PMS, CRS, channel manager, pasarela de pago, CRM)."},
  {"t": "4. Contenedores y flujos (15 min)", "d": "Las piezas principales (front, API gateway, servicios, BD, caché, bus de eventos) y el recorrido de 1-2 casos de uso clave: qué es síncrono y qué asíncrono."},
  {"t": "5. Datos e integraciones (5 min)", "d": "Qué datos maneja cada pieza, quién es el dueño, qué BD y por qué; contratos con terceros (REST, eventos, XML/SOAP) e idempotencia."},
  {"t": "6. Transversales (5 min)", "d": "Seguridad (identidad, cifrado, secretos), observabilidad (logs, métricas, trazas), despliegue (cloud, multi-AZ, CI/CD), escalado y coste."},
  {"t": "7. Riesgos, trade-offs y ADR (5 min)", "d": "Qué decides, qué alternativa descartas y por qué; riesgos con su mitigación; qué harías en la fase 2."},
  {"t": "8. Cierre (2 min)", "d": "Resumen en 4 frases: problema, solución, decisiones clave, siguientes pasos. Preguntas al entrevistador."}],
 "niveles": [
  {"n": "Cero", "p": ["Qué es un HLD y en qué se diferencia de un LLD", "Qué te van a pedir en un live", "Las partes de un documento HLD"]},
  {"n": "Junior", "p": ["Hacer preguntas aclaratorias y apuntar supuestos", "Dibujar contexto y contenedores de un caso", "Elegir síncrono o asíncrono con un motivo"]},
  {"n": "Senior", "p": ["Cubrir los no funcionales con números", "Explicar trade-offs y descartar alternativas", "Seguridad, observabilidad y despliegue sin que te lo pidan"]},
  {"n": "Experto", "p": ["Gestionar el tiempo y cambiar de rumbo si cambian los requisitos", "Plan de migración y fases (MVP → fase 2)", "Defender el diseño ante preguntas difíciles con calma"]}],
 "comandos": [
  {"c": "«Antes de dibujar, déjame aclarar un par de cosas»", "q": "Abre así siempre: demuestra método y evita diseñar el problema equivocado."},
  {"c": "«Voy a asumir que… ¿te parece bien?»", "q": "Cuando falta un dato, haces un supuesto explícito y sigues."},
  {"c": "«Esto lo dejo fuera de alcance para esta primera versión»", "q": "Acotar es de arquitecto: no intentas resolverlo todo en 45 minutos."},
  {"c": "«Aquí hay un trade-off: gano X pero pierdo Y»", "q": "La frase más valorada en un live: no hay soluciones perfectas, hay decisiones."},
  {"c": "«Esto lo dejaría en un ADR»", "q": "Las decisiones importantes se documentan con contexto, alternativas y consecuencias."},
  {"c": "«No lo he usado en producción, pero lo plantearía así…»", "q": "Honestidad + razonamiento: mucho mejor que inventar."},
  {"c": "«Si tuviera más tiempo, profundizaría en…»", "q": "Cierre elegante: enseña que conoces los límites de tu diseño."}],
 "sipasa": [
  {"s": "Te dan el caso y te quedas en blanco", "m": ["Respira y empieza por preguntas: usuarios, volumen, sistemas existentes", "Escribe los requisitos en la pizarra", "Dibuja primero la caja del sistema y los externos"], "c": "El método te saca del bloqueo: siempre puedes empezar por aclarar y por el contexto."},
  {"s": "A mitad del live te cambian un requisito («ahora tiene que funcionar si cae una región»)", "m": ["Repite el nuevo requisito en voz alta", "Di qué piezas cambian (BD replicada, DNS con failover, activo-pasivo)", "Explica el coste de ese cambio"], "c": "Lo que evalúan es cómo adaptas el diseño, no que lo tuvieras previsto."},
  {"s": "Te preguntan por una tecnología que no conoces", "m": ["Dilo con naturalidad", "Explica qué problema resolverías y con qué tipo de pieza", "Compárala con algo que sí conoces"], "c": "Razonar desde el problema vale más que nombrar productos."},
  {"s": "Quedan 10 minutos y solo tienes cajas", "m": ["Para y prioriza: no funcionales, seguridad y riesgos", "Resume decisiones y trade-offs", "Di qué harías después"], "c": "Gestionar el tiempo también se evalúa: un diseño completo a alto nivel gana a uno perfecto a medias."}],
 "trucos": [
  "HLD = qué piezas y cómo se hablan. LLD = clases, tablas y endpoints al detalle. En el live te piden HLD: no bajes a código.",
  "Orden de oro: preguntar → no funcionales → contexto → contenedores → datos → transversales → riesgos → cierre.",
  "Habla mientras dibujas: el entrevistador evalúa cómo piensas, no lo bonito que queda.",
  "Cada flecha con verbo y protocolo: «envía reserva (HTTPS)», «publica ARI (evento)».",
  "Pon números aunque sean aproximados: usuarios, peticiones por segundo, datos por año.",
  "Usa el sector: CRS, PMS, channel manager, ARI, overbooking. En RIU suma mucho."],
 "practica": [
  "Simulacro 1 (45 min): HLD del motor de reservas de la web y la app de una cadena hotelera.",
  "Simulacro 2 (45 min): HLD del check-in online con app y llave digital.",
  "Simulacro 3 (45 min): HLD de la migración del CRS legado a la nube sin parar la venta."],
 "urls": ["https://c4model.com/", "https://github.com/donnemartin/system-design-primer", "https://arc42.org/overview"]},
]

COLORES = ["#ff3d7f", "#2f6bff", "#ff7a00", "#00b37e", "#7a3cff", "#00a6c7", "#e8364f", "#d6008a", "#1f9e3a", "#ffb800"]
for _t in TEMAS:
    _t["id"] = f"tema-{_t['n']}"
