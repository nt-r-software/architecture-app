# Tema 0. Glosario: la jerga del arquitecto

Cada palabra en una línea y con un ejemplo. Parte 1 = lo básico; parte 2 = lo avanzado.

## Parte 1: lo básico

### Básicos

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Arquitectura de software** | Las decisiones importantes de un sistema: sus piezas, cómo se relacionan y los principios que guían su evolución. Lo que es caro cambiar después. | Elegir microservicios con eventos en vez de un monolito con una única base de datos. |
| **Arquitecto de software** | Persona que toma y explica esas decisiones, equilibrando necesidades técnicas y de negocio. | Decide cómo se comunican los servicios y revisa que los equipos lo sigan. |
| **Arquitecto de soluciones** | Diseña la solución completa para un problema de negocio concreto, a menudo combinando productos y servicios cloud. | Diseña cómo integrar el nuevo CRM con el ERP y la web. |
| **Arquitecto empresarial** | Mira toda la empresa: qué sistemas hay, cómo se alinean con la estrategia y qué se retira. | Decide que todas las áreas usarán un único sistema de identidad. |
| **Arquitecto cloud** | Especialista en diseñar sobre AWS, Azure o GCP: red, cuentas, seguridad, coste. | Diseña la landing zone multi-cuenta de la empresa. |
| **Stakeholder** | Cualquier persona o grupo con interés en el sistema: negocio, usuarios, seguridad, operaciones, legal. | El responsable de seguridad es un stakeholder de la nueva app de pagos. |
| **Requisito funcional** | Lo que el sistema hace. | «El usuario puede descargar su factura en PDF». |
| **Requisito no funcional** | Cómo de bien lo hace: rendimiento, disponibilidad, seguridad, coste… Debe tener un número. | «El 99 % de las búsquedas responden en menos de 300 ms». |
| **Atributo de calidad** | Otro nombre de los requisitos no funcionales, también llamados «-ilities» (escalabilidad, mantenibilidad…). | La disponibilidad es el atributo de calidad que manda en un sistema de urgencias. |
| **Trade-off** | Compromiso: ganar algo a cambio de perder otra cosa. Toda decisión de arquitectura tiene uno. | Usar una caché da velocidad a cambio de datos que pueden estar un poco desactualizados. |
| **Restricción** | Condición que no se puede negociar y limita las opciones. | «Los datos deben quedarse en la UE» por el RGPD. |
| **Escalabilidad** | Capacidad de atender más carga añadiendo recursos sin rediseñar. | Pasar de 1 000 a 100 000 usuarios añadiendo instancias. |
| **Disponibilidad** | Porcentaje de tiempo que el sistema funciona y responde. | 99,9 % de disponibilidad permite unas 8,7 horas de caída al año. |
| **Fiabilidad** | Que el sistema haga lo correcto de forma consistente y se recupere de los fallos. | Un pago no se pierde aunque se caiga un servidor a mitad. |
| **Mantenibilidad** | Facilidad para entender, cambiar y arreglar el sistema. | Añadir un método de pago nuevo lleva 2 días y no 2 meses. |
| **Rendimiento** | Lo rápido que responde (latencia) y cuánto trabajo aguanta (throughput). | La página de producto carga en 200 ms con 1 000 usuarios a la vez. |
| **Latencia** | Tiempo que tarda una petición en obtener respuesta. | La API responde en 120 ms. |
| **Throughput** | Cantidad de trabajo por unidad de tiempo. | El sistema procesa 5 000 pedidos por minuto. |

### Estilos y patrones

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Monolito** | Aplicación que se despliega entera como una sola pieza. | Toda la tienda (catálogo, pedidos, pagos) en un único .jar. |
| **Microservicios** | Sistema dividido en servicios pequeños, independientes y desplegables por separado, cada uno con sus datos. | Catálogo, Pedidos y Pagos son servicios distintos con su propio equipo. |
| **Serverless** | Ejecutar código sin gestionar servidores; el proveedor escala y cobras por uso. | Una Lambda que redimensiona cada imagen subida a S3. |
| **Arquitectura en capas** | Organizar el código en presentación, negocio y datos; cada capa usa solo la de abajo. | Controlador → servicio → repositorio → base de datos. |
| **Cliente-servidor** | Un cliente pide y un servidor responde. La base de la web. | El navegador (cliente) pide la página al servidor web. |
| **Legacy (legado)** | Sistema antiguo que sigue en uso y es difícil de cambiar. | El ERP de 2005 que nadie se atreve a tocar. |

### Diagramas y documentación

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Diagrama de arquitectura** | Dibujo que explica las piezas de un sistema y cómo se relacionan, pensado para un público concreto. | El diagrama de contenedores que enseñas al equipo nuevo. |
| **Modelo C4** | Forma de dibujar arquitectura en 4 niveles de zoom: Contexto, Contenedores, Componentes y Código. | Primero el sistema como una caja, luego sus apps y bases de datos. |
| **Diagrama de contexto** | C4 nivel 1: tu sistema como una caja con los usuarios y sistemas externos que lo rodean. | La tienda online, los clientes, la pasarela de pago y el servicio de correo. |
| **Diagrama de contenedores** | C4 nivel 2: las piezas desplegables (apps, BDs, colas) y cómo se comunican. | SPA → API REST → PostgreSQL, y API → SQS → worker. |
| **Diagrama de secuencia** | Muestra en orden temporal los mensajes entre participantes. | Login: navegador → app → proveedor de identidad → app. |
| **UML** | Lenguaje estándar de diagramas de software (clases, secuencia, componentes, despliegue…). | Un diagrama de clases UML del módulo de pedidos. |
| **Diagrama entidad-relación (ER)** | Dibujo de las tablas o entidades y sus relaciones. | Cliente 1—N Pedido N—M Producto. |
| **ADR** | Architecture Decision Record: documento corto con una decisión, su contexto, alternativas y consecuencias. | ADR-007: «Usamos PostgreSQL en vez de MongoDB porque…». |
| **Leyenda** | Explicación de qué significan los colores, formas y líneas de un diagrama. | Línea discontinua = asíncrono; caja gris = sistema externo. |
| **Diagramas como código** | Diagramas escritos en texto (Mermaid, PlantUML) y versionados en git. | Un bloque mermaid en el README que se actualiza en la misma PR. |

### Diseño y DDD

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Acoplamiento** | Grado en que una pieza depende de otra. Mucho acoplamiento = cambiar una rompe la otra. | Si Pedidos lee directamente las tablas de Clientes, están muy acoplados. |
| **Cohesión** | Grado en que lo que está dentro de un módulo pertenece junto. | Un módulo de Facturación con todo lo de facturas y nada más. |
| **SOLID** | Cinco principios de diseño: responsabilidad única, abierto/cerrado, Liskov, segregación de interfaces e inversión de dependencias. | Separar la clase que calcula el precio de la que lo guarda en BD. |
| **DRY** | Don't Repeat Yourself: no duplicar conocimiento. | La regla del IVA vive en un solo sitio. |
| **KISS** | Keep It Simple: la solución más simple que funcione. | Un cron diario en vez de un sistema de streaming para un informe. |
| **YAGNI** | You Aren't Gonna Need It: no construyas lo que todavía no se necesita. | No añadir soporte multi-moneda hasta que haya clientes fuera del euro. |
| **Separación de responsabilidades** | Cada parte se ocupa de un asunto distinto. | La vista no calcula impuestos; solo los muestra. |

### Integración y APIs

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **API** | Interfaz para que los programas se comuniquen entre sí. | La app del móvil llama a la API para obtener los pedidos. |
| **REST** | Estilo de API sobre HTTP con recursos (URLs) y verbos (GET, POST, PUT, DELETE). | GET /pedidos/42 devuelve el pedido 42. |
| **Endpoint** | Una dirección concreta de la API. | POST /pagos |
| **JSON** | Formato de texto para intercambiar datos. | {"id": 42, "total": 19.99} |
| **Síncrono** | Quien llama espera la respuesta antes de seguir. | La web llama a la API y espera el precio. |
| **Asíncrono** | Quien envía no espera: deja el mensaje y sigue. | El pedido se guarda y el email se envía después desde una cola. |
| **Cola de mensajes** | Buzón donde un productor deja mensajes que un consumidor procesa a su ritmo. | SQS con los pedidos pendientes de facturar. |
| **Evento** | Mensaje que avisa de que algo ha pasado, en pasado. | «PedidoCreado» con el id del pedido. |
| **Pub/Sub** | Publicar/suscribir: un mensaje llega a todos los suscriptores interesados. | SNS envía «PedidoCreado» a Facturación y a Envíos. |
| **API Gateway** | Puerta de entrada a las APIs: autenticación, límites de uso, enrutado. | Kong valida la API key antes de pasar la petición al servicio. |
| **Webhook** | Llamada HTTP que un sistema hace a otro cuando ocurre algo. | Stripe llama a tu URL cuando un pago se completa. |

### Datos

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Base de datos relacional** | Datos en tablas con relaciones, consultas SQL y transacciones. | PostgreSQL con tablas clientes y pedidos. |
| **NoSQL** | Bases de datos no relacionales: documentos, clave-valor, columnas, grafos. | DynamoDB guardando sesiones por id de usuario. |
| **Transacción** | Grupo de operaciones que se hacen todas o ninguna. | Restar dinero de una cuenta y sumarlo en otra. |
| **ACID** | Atomicidad, Consistencia, Aislamiento y Durabilidad: garantías de las transacciones clásicas. | Una transferencia bancaria nunca se queda a medias. |
| **Índice** | Estructura que acelera las búsquedas en una tabla, a costa de escrituras algo más lentas. | Índice por email para encontrar al usuario al hacer login. |
| **Caché** | Copia rápida (en memoria) de datos que se leen mucho. | Redis guarda la ficha de producto 5 minutos. |
| **Réplica** | Copia de una base de datos que se mantiene sincronizada. | Una réplica de lectura para los informes. |
| **Backup** | Copia de seguridad para restaurar datos perdidos. | Snapshot diario de RDS guardado 30 días. |

### Escala y resiliencia

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Escalado vertical** | Dar más potencia a la misma máquina (scale up). | Pasar de 4 a 16 GB de RAM. |
| **Escalado horizontal** | Añadir más máquinas iguales (scale out). | Pasar de 2 a 6 instancias detrás del balanceador. |
| **Balanceador de carga** | Reparte las peticiones entre varias instancias y quita las que fallan. | Un ALB delante de 3 servidores web. |
| **Autoescalado** | Añadir o quitar instancias automáticamente según la carga. | El ASG sube a 6 instancias cuando la CPU pasa del 70 %. |
| **Stateless** | Servicio que no guarda estado entre peticiones; cualquier instancia puede atender a cualquiera. | La sesión va en un token o en Redis, no en la memoria del servidor. |
| **SPOF** | Single Point of Failure: pieza que si cae, tumba todo. | Una sola base de datos sin réplica. |
| **Alta disponibilidad (HA)** | Diseño para que el sistema siga funcionando aunque falle una parte. | Instancias en 3 zonas de disponibilidad. |
| **CDN** | Red de servidores repartidos por el mundo que sirven contenido cerca del usuario. | CloudFront sirve las imágenes desde Madrid a usuarios de Madrid. |
| **Timeout** | Tiempo máximo que esperas una respuesta antes de rendirte. | Si Pagos no responde en 2 s, devolvemos error. |

### Cloud

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Nube (cloud)** | Usar infraestructura de un proveedor por internet, pagando por uso. | Servidores, bases de datos y colas en AWS. |
| **Región** | Zona geográfica del proveedor cloud con varios centros de datos. | eu-south-2 (España). |
| **Zona de disponibilidad (AZ)** | Centro de datos aislado dentro de una región. | eu-west-1a y eu-west-1b. |
| **IaaS, PaaS, SaaS** | Infraestructura, plataforma o software como servicio: de más control a menos gestión. | EC2 (IaaS), Elastic Beanstalk (PaaS), Gmail (SaaS). |
| **Servicio gestionado** | Servicio cuyo mantenimiento (parches, backups, escalado) hace el proveedor. | RDS en vez de instalar PostgreSQL en una EC2. |
| **Infraestructura como código (IaC)** | Definir la infraestructura en archivos de código versionados. | Terraform crea la VPC, el ALB y las instancias. |
| **VPC** | Red privada virtual dentro de la nube. | Una VPC con subredes públicas y privadas en 2 AZ. |
| **Contenedor** | Paquete con la app y sus dependencias que corre igual en cualquier sitio. | Una imagen Docker de la API. |

### Seguridad y operación

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Autenticación** | Comprobar quién eres. | Login con usuario, contraseña y MFA. |
| **Autorización** | Comprobar qué puedes hacer. | Solo los administradores pueden borrar productos. |
| **Mínimo privilegio** | Dar a cada usuario o servicio solo los permisos imprescindibles. | La Lambda solo puede leer de un bucket concreto. |
| **Cifrado** | Transformar datos para que solo quien tiene la clave los lea. En tránsito (TLS) y en reposo. | HTTPS en la web y discos cifrados con KMS. |
| **Observabilidad** | Capacidad de entender qué pasa dentro del sistema a partir de métricas, logs y trazas. | Ver en Grafana que la latencia sube y en Jaeger qué servicio la causa. |
| **Deuda técnica** | Atajos o decisiones subóptimas que hay que «pagar» después con trabajo extra. | Copiar y pegar el código de facturación en 3 servicios para llegar a la fecha. |

### Siglas y jerga

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Happy path** | El camino en el que todo sale bien. | El usuario paga y el pago se aprueba a la primera. |
| **Big bang** | Cambiarlo todo de golpe en un único gran lanzamiento. Arriesgado. | Reescribir el sistema entero y apagarlo el lunes. |
| **Bottleneck (cuello de botella)** | La pieza más lenta, que limita al resto. | La base de datos aguanta 500 escrituras/s y el resto 5 000. |
| **Boilerplate** | Código repetitivo de relleno que hay que escribir siempre. | Los getters, setters y configuración de cada servicio. |
| **Greenfield / Brownfield** | Proyecto desde cero / proyecto sobre sistemas ya existentes. | Un producto nuevo es greenfield; migrar el ERP es brownfield. |
| **PoC** | Proof of Concept: prueba rápida para ver si una idea funciona. | Una PoC de 1 semana con Kafka antes de decidir. |
| **MVP** | Producto mínimo viable: lo justo para validar con usuarios reales. | Primera versión de la app solo con catálogo y pago con tarjeta. |
| **Spike** | Tarea corta de investigación para reducir incertidumbre. | Un spike de 2 días para probar GraphQL. |
| **Bus factor** | Cuántas personas tendrían que irse para que el proyecto se quedara bloqueado. | Bus factor 1: solo Ana sabe desplegar. |
| **Silver bullet** | «Bala de plata»: solución mágica que lo arregla todo. No existe. | «Kubernetes no es una bala de plata». |

### Travel tech

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **PMS** | Property Management System: el software de gestión de cada hotel (check-in, habitaciones, facturas). | Recepción hace el check-in en el PMS. |
| **CRS** | Central Reservation System: inventario, tarifas y reservas de toda la cadena. | Todas las reservas, vengan de donde vengan, acaban en el CRS. |
| **Motor de reservas (booking engine)** | La parte de la web o app donde el cliente busca y reserva directamente. | riu.com muestra precios y reserva a través del booking engine. |
| **Channel manager** | Software que reparte disponibilidad y tarifas a las OTAs y recibe sus reservas. | Cambias un precio y el channel manager lo envía a Booking y Expedia. |
| **OTA (agencia online)** | Online Travel Agency: web que vende hoteles de muchas cadenas. | Booking.com y Expedia son OTAs. |
| **GDS** | Global Distribution System: red que conecta hoteles, aerolíneas y agencias de viaje. | Amadeus y Sabre son GDS. |
| **ARI** | Availability, Rates and Inventory: disponibilidad, tarifas e inventario que se publican a los canales. | Cada cambio de precio es una actualización de ARI. |
| **Overbooking** | Vender más habitaciones de las que hay. | Dos canales venden a la vez la última habitación doble. |
| **Touroperador** | Empresa que vende paquetes de viaje y suele contratar cupos de habitaciones. | Un touroperador alemán con 50 habitaciones reservadas por temporada. |
| **Programa de fidelización** | Puntos y ventajas para clientes que repiten. | Un cliente con nivel alto recibe mejoras de habitación. |

### Live de HLD

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **HLD (diseño de alto nivel)** | High-Level Design: las piezas de una solución, cómo se comunican, dónde están los datos y cómo se cumplen los no funcionales. | En la validación técnica te piden un HLD en directo del motor de reservas. |
| **LLD (diseño de bajo nivel)** | Low-Level Design: el detalle de cada pieza: clases, tablas, endpoints, algoritmos. | Después del HLD, cada equipo hace el LLD de su servicio. |
| **Validación técnica (VT)** | Prueba técnica que hace el cliente o la consultora antes de incorporar a alguien. | La VT para arquitectura es un live de HLD de 45-60 minutos. |
| **Pensar en voz alta** | Explicar lo que vas pensando mientras diseñas para que el entrevistador vea tu razonamiento. | «Pongo una caché aquí porque hay 1000 búsquedas por reserva». |
| **Supuesto (assumption)** | Dato que das por bueno cuando nadie te lo ha dicho, y lo dices en voz alta. | «Asumo 2 millones de búsquedas al día; si es más, cambio la caché». |
| **Fuera de alcance (out of scope)** | Lo que decides no resolver en esta versión del diseño. | «El programa de fidelización queda fuera de alcance del MVP». |
| **Preguntas aclaratorias** | Las preguntas que haces al principio para entender usuarios, volumen, sistemas existentes y restricciones. | «¿Esto lo usan solo huéspedes o también agencias?» |
| **Caso de uso clave** | El flujo más importante del sistema, el que recorres de punta a punta en el diseño. | Buscar disponibilidad y reservar una habitación. |

## Parte 2: lo avanzado

### Básicos

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Ley de Conway** | Los sistemas acaban reflejando la estructura de comunicación de la organización que los crea. | Tres equipos acaban creando tres servicios aunque fueran a hacer uno. |
| **Maniobra inversa de Conway** | Organizar los equipos según la arquitectura que quieres conseguir. | Crear un equipo por bounded context para tener servicios independientes. |
| **Puerta de una dirección / dos direcciones** | Decisiones irreversibles (piensa mucho) frente a reversibles (decide rápido). | Elegir el proveedor cloud es de una dirección; el framework de logs, de dos. |
| **Arquitectura evolutiva** | Arquitectura diseñada para cambiar de forma guiada e incremental. | Fitness functions en el CI comprueban que nadie rompe las reglas al evolucionar. |
| **Fitness function** | Comprobación automática de que el sistema cumple una característica de arquitectura. | Un test con ArchUnit que falla si el dominio importa clases de Spring. |

### Estilos y patrones

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Monolito modular** | Un solo despliegue dividido en módulos con fronteras estrictas. | Shopify: un monolito enorme pero partido en componentes. |
| **Monolito distribuido** | Microservicios tan acoplados que hay que desplegarlos juntos. Lo peor de ambos mundos. | Cambiar un campo obliga a desplegar 6 servicios a la vez. |
| **Big ball of mud** | «Gran bola de barro»: sistema sin estructura donde todo depende de todo. | Nadie se atreve a tocar nada porque no sabe qué se rompe. |
| **SOA** | Arquitectura orientada a servicios: servicios de empresa reutilizables, a menudo con un bus central. | Servicios SOAP conectados por un ESB. |
| **ESB** | Enterprise Service Bus: bus central que enruta y transforma mensajes entre sistemas. | Un bus que traduce XML entre el CRM y el ERP. |
| **Arquitectura orientada a eventos (EDA)** | Los componentes se comunican publicando y reaccionando a eventos. | Pedidos publica «PedidoPagado» y Envíos reacciona. |
| **CQRS** | Separar el modelo de escritura (comandos) del de lectura (consultas). | Escribe en PostgreSQL y lee de un índice de Elasticsearch optimizado. |
| **Event Sourcing** | Guardar todos los eventos que cambiaron el estado en vez del estado final. | La cuenta guarda Ingreso 100, Retirada 30; el saldo (70) se calcula. |
| **Strangler Fig** | Migrar un legado poco a poco, sustituyendo funcionalidades detrás de una fachada. | Primero el catálogo va al nuevo sistema, luego los pedidos, al final se apaga el viejo. |
| **Coreografía** | Cada servicio reacciona a eventos por su cuenta, sin director. | Pagos escucha «PedidoCreado» y publica «PagoHecho». |
| **Orquestación** | Un componente central dirige los pasos de un proceso. | Step Functions llama a Stock, luego a Pagos, luego a Envíos. |
| **Microfrontends** | Partir el frontend en piezas de distintos equipos que se componen en una sola web. | El carrito y el buscador son apps distintas en la misma página. |
| **Cold start** | Retraso del primer arranque de una función serverless. | La primera llamada a la Lambda tarda 2 s; las siguientes, 50 ms. |
| **Sidecar** | Contenedor auxiliar junto al principal que añade funciones (proxy, logs). | Envoy como sidecar en cada pod de la service mesh. |
| **Service mesh** | Capa de red entre servicios que da mTLS, reintentos y métricas sin tocar el código. | Istio cifra todo el tráfico entre pods. |

### Diagramas y documentación

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **arc42** | Plantilla de documentación de arquitectura con 12 secciones (contexto, restricciones, decisiones, riesgos…). | El documento de arquitectura del proyecto sigue arc42. |
| **Vistas 4+1** | Modelo de Kruchten: vistas lógica, de proceso, de desarrollo y física, unidas por escenarios. | La vista física muestra los servidores; la lógica, los módulos. |
| **ArchiMate** | Lenguaje de modelado para arquitectura empresarial (negocio, aplicaciones, tecnología). | Un mapa de las capacidades de negocio y las aplicaciones que las soportan. |
| **Structurizr** | Herramienta de Simon Brown para C4: un modelo en texto y muchas vistas generadas. | Un archivo workspace.dsl genera contexto, contenedores y despliegue. |
| **RFC (documento de diseño)** | Propuesta escrita que se comparte para recibir comentarios antes de decidir. | RFC: «Migrar la autenticación a OIDC», abierta 1 semana a comentarios. |
| **Radar tecnológico** | Mapa de tecnologías clasificadas en adoptar, probar, evaluar y evitar. | El radar de la empresa pone Kafka en «adoptar» y SOAP en «evitar». |

### Diseño y DDD

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **DDD** | Domain-Driven Design: diseñar el software a partir del dominio de negocio y su lenguaje. | Modelar Seguros con pólizas, siniestros y primas, como habla el negocio. |
| **Bounded context** | Límite dentro del cual un modelo y sus palabras tienen un significado único. | «Producto» en Catálogo (fotos, descripción) no es lo mismo que en Almacén (peso, ubicación). |
| **Lenguaje ubicuo** | Vocabulario común entre negocio y técnicos que se usa también en el código. | Si negocio dice «reserva», la clase se llama Reserva. |
| **Agregado** | Grupo de objetos que se modifica como una unidad y mantiene sus reglas consistentes. | Pedido con sus líneas: no se toca una línea sin pasar por el Pedido. |
| **Entidad** | Objeto con identidad propia que persiste en el tiempo. | Un Cliente con id 123 aunque cambie de dirección. |
| **Value object** | Objeto sin identidad, definido solo por sus valores e inmutable. | Dinero(10, EUR) o una Dirección. |
| **Evento de dominio** | Algo relevante que ha pasado en el negocio. | «PolizaRenovada». |
| **Context map** | Mapa de los bounded contexts y cómo se relacionan. | Pedidos es cliente de Pagos; Envíos usa una ACL con el sistema del transportista. |
| **Capa anticorrupción (ACL)** | Traductor que protege tu modelo de los conceptos de otro sistema. | Un adaptador convierte el «CUST_REC» del legado en tu Cliente. |
| **Event Storming** | Taller con post-its para descubrir eventos, comandos y agregados del negocio. | Pared llena de post-its naranjas: «Pedido pagado», «Pedido enviado». |
| **Arquitectura hexagonal** | Puertos y adaptadores: el dominio en el centro y el exterior conectado por interfaces. | Un puerto RepositorioPedidos con adaptadores PostgreSQL y en memoria para tests. |
| **Clean Architecture** | Capas concéntricas donde las dependencias siempre apuntan hacia el dominio. | Los casos de uso no conocen Spring ni la base de datos. |
| **Inversión de dependencias** | Los módulos de alto nivel dependen de abstracciones, no de detalles. | El servicio de pedidos depende de una interfaz Notificador, no de SendGrid. |
| **Inyección de dependencias** | Pasar a un objeto sus dependencias desde fuera en vez de crearlas dentro. | El constructor recibe el repositorio; en tests le pasas uno falso. |

### Integración y APIs

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **gRPC** | Llamadas remotas rápidas en binario (Protobuf) sobre HTTP/2. | Pedidos llama a Stock por gRPC en 3 ms. |
| **GraphQL** | Lenguaje de consultas donde el cliente pide exactamente los campos que necesita. | La app móvil pide solo nombre y foto del producto. |
| **OpenAPI** | Estándar para describir APIs REST en YAML/JSON. | openapi.yaml genera la documentación y los clientes. |
| **AsyncAPI** | Como OpenAPI pero para APIs asíncronas y eventos. | Describe el topic «pedidos» y el esquema de «PedidoCreado». |
| **BFF** | Backend for Frontend: un backend a medida para cada tipo de cliente. | Un BFF para la app móvil y otro para la web. |
| **Idempotencia** | Repetir la misma operación da el mismo resultado que hacerla una vez. | Reintentar un pago con la misma Idempotency-Key no cobra dos veces. |
| **DLQ** | Dead Letter Queue: cola donde van los mensajes que fallan repetidamente. | Tras 3 intentos, el mensaje va a pedidos-dlq y salta una alarma. |
| **At-least-once** | Garantía de entrega «al menos una vez»: puede haber duplicados. | SQS estándar puede entregar el mismo mensaje dos veces. |
| **Exactly-once** | Entrega «exactamente una vez». Muy difícil; en la práctica, al menos una vez + idempotencia. | Kafka con transacciones y consumidores idempotentes. |
| **Saga** | Transacción larga dividida en pasos locales con compensaciones si algo falla. | Reservar stock → cobrar → si falla el cobro, liberar stock. |
| **Compensación** | Acción que deshace el efecto de un paso anterior en una saga. | Reembolsar el pago si no hay stock. |
| **Patrón outbox** | Guardar el evento en una tabla de la misma BD y publicarlo después, para no perderlo. | INSERT pedido + INSERT outbox en la misma transacción; un proceso lo publica en Kafka. |
| **Contract testing** | Pruebas que comprueban que cliente y proveedor cumplen el contrato de la API. | Pact detecta que Pedidos ha quitado un campo que usa la app. |
| **Breaking change** | Cambio que rompe a los clientes existentes. | Renombrar el campo «total» a «importe». |
| **Kafka** | Plataforma de streaming: log distribuido y ordenado de eventos que se puede releer. | Topic «pedidos» con 12 particiones y 7 días de retención. |
| **Backpressure** | Mecanismo para que un consumidor lento frene al productor. | La cola crece y el productor reduce el ritmo. |

### Datos

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Teorema CAP** | Con una partición de red, un sistema distribuido elige consistencia o disponibilidad. | Un banco prefiere C (rechazar) a dar saldos incorrectos. |
| **PACELC** | Extiende CAP: si hay Partición, A o C; si no (Else), Latencia o Consistencia. | DynamoDB por defecto elige latencia con lecturas eventualmente consistentes. |
| **BASE** | Basically Available, Soft state, Eventual consistency: alternativa a ACID en sistemas distribuidos. | Los likes de una red social se cuentan con consistencia eventual. |
| **Consistencia eventual** | Todos acabarán viendo el mismo dato, pero no al instante. | Publicas una foto y tu amigo la ve 2 segundos después. |
| **Consistencia fuerte** | Toda lectura ve la última escritura. | Tras pagar, el saldo mostrado ya es el nuevo. |
| **Sharding** | Partir los datos entre varios servidores según una clave. | Clientes A-M en un servidor, N-Z en otro. |
| **Partición caliente** | Una partición recibe mucho más tráfico que las demás y se satura. | Todo el tráfico de un famoso cae en la misma partición. |
| **Persistencia políglota** | Usar distintas bases de datos según la necesidad de cada servicio. | PostgreSQL para pedidos, Redis para sesiones, Elasticsearch para búsqueda. |
| **Cache-aside** | La app busca en caché; si no está, lee de la BD y la guarda en caché. | Leer producto: Redis → si falla, PostgreSQL → guardar en Redis. |
| **TTL** | Time To Live: tiempo que un dato vive en caché antes de caducar. | TTL de 300 s para los precios. |
| **Invalidación de caché** | Borrar o actualizar la caché cuando cambia el dato original. | Al cambiar el precio, se borra la clave producto:42. |
| **Retraso de replicación** | Tiempo que tarda una réplica en tener los últimos cambios. | La réplica va 2 s por detrás de la primaria. |
| **OLTP / OLAP** | Procesado de transacciones del día a día / procesado analítico de grandes volúmenes. | PostgreSQL de la tienda (OLTP) y Redshift para informes (OLAP). |
| **Data lake** | Almacén de datos en bruto, de todo tipo, normalmente en S3. | Logs, CSVs y eventos guardados en S3 para análisis posterior. |
| **Data warehouse** | Base de datos analítica con datos limpios y estructurados. | Snowflake con las ventas por día y región. |
| **CDC** | Change Data Capture: capturar los cambios de una BD y emitirlos como eventos. | Debezium lee el log de PostgreSQL y lo publica en Kafka. |
| **ETL / ELT** | Extraer, transformar y cargar datos (o cargar y luego transformar). | Un job nocturno lleva los pedidos al data warehouse. |
| **Data mesh** | Los datos como producto, propiedad de cada dominio, en vez de un equipo central. | El equipo de Pedidos publica su dataset de pedidos con SLA. |

### Escala y resiliencia

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Percentil (p95, p99)** | Valor por debajo del cual queda ese % de las medidas. Mejor que la media. | p99 = 800 ms: el 1 % de las peticiones tarda más de 800 ms. |
| **Circuit breaker** | Deja de llamar a un servicio que falla durante un tiempo y responde con un plan B. | Si Recomendaciones falla 5 veces, durante 30 s se muestran los más vendidos. |
| **Backoff exponencial** | Esperar cada vez más entre reintentos (1, 2, 4, 8 s). | El cliente reintenta el pago con esperas crecientes. |
| **Jitter** | Aleatoriedad añadida a las esperas para que los clientes no reintenten todos a la vez. | Esperar entre 3 y 5 s en vez de exactamente 4. |
| **Bulkhead** | Mamparo: aislar recursos para que un fallo no hunda todo el barco. | Pools de conexiones separados para Pagos y para Informes. |
| **Rate limiting** | Limitar las peticiones por cliente y tiempo. | 100 peticiones por minuto por API key. |
| **Thundering herd** | Estampida: muchos clientes atacan a la vez, por ejemplo al expirar una caché o al volver un servicio. | Caduca la caché de la portada y 10 000 peticiones van a la BD. |
| **Fallo en cascada** | Un fallo que se propaga de servicio en servicio. | Pagos va lento, Pedidos agota sus hilos esperando y cae también. |
| **Degradación elegante** | Seguir dando el servicio principal cuando falla algo secundario. | Sin el servicio de reseñas, la ficha de producto se ve igual. |
| **RTO** | Recovery Time Objective: tiempo máximo para volver a funcionar tras un desastre. | RTO de 1 hora. |
| **RPO** | Recovery Point Objective: máximo de datos que se pueden perder, medido en tiempo. | RPO de 5 minutos: backups o réplica cada 5 min. |
| **Pilot light / Warm standby** | Estrategias de DR: lo mínimo encendido en otra región / una copia reducida funcionando. | Base de datos replicada en otra región y servidores apagados (pilot light). |
| **Activo-activo** | Varias regiones o sitios sirviendo tráfico a la vez. | Usuarios de Europa en Irlanda y de América en Virginia. |
| **Chaos engineering** | Provocar fallos controlados para comprobar que el sistema aguanta. | Apagar una AZ un martes por la mañana en un game day. |
| **Arquitectura basada en celdas** | Copias aisladas del sistema (celdas) que sirven a parte de los clientes, para limitar el impacto de un fallo. | Cada celda atiende al 10 % de clientes; si cae una, el 90 % sigue. |
| **Back-of-the-envelope** | Cálculo rápido de servilleta para estimar capacidad. | 10 M peticiones/día ≈ 115/s de media, pico ×3 ≈ 350/s. |

### Cloud

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Well-Architected Framework** | Guía de AWS con 6 pilares para revisar arquitecturas. | Revisión Well-Architected antes de salir a producción. |
| **Landing zone** | Entorno multi-cuenta preconfigurado y seguro donde se despliegan las cargas. | Control Tower crea cuentas de log, seguridad y por equipo. |
| **SCP** | Service Control Policy: límite de permisos para cuentas de AWS Organizations. | Prohibir crear recursos fuera de la UE. |
| **Las 7 R de migración** | Retire, Retain, Rehost, Relocate, Repurchase, Replatform, Refactor. | Rehost (lift-and-shift) del intranet; refactor del producto principal. |
| **Lift-and-shift** | Migrar a la nube tal cual, sin rediseñar (rehost). | Mover las máquinas virtuales a EC2 sin tocar la app. |
| **Vendor lock-in** | Dependencia fuerte de un proveedor que hace caro cambiar. | Usar DynamoDB a fondo dificulta irse a otra nube. |
| **Modelo de responsabilidad compartida** | El proveedor asegura la nube; el cliente asegura lo que mete en ella. | AWS parchea el hardware; tú, tu sistema operativo en EC2. |
| **Pets vs cattle** | Servidores mascota (únicos, cuidados a mano) vs ganado (iguales y reemplazables). | Si una instancia falla, el ASG la reemplaza: es ganado. |
| **FinOps** | Práctica de gestionar y optimizar el coste de la nube entre técnicos y finanzas. | Etiquetas por equipo y revisión mensual de costes. |
| **Multi-tenant** | Una sola instalación que sirve a varios clientes (inquilinos) aislados. | Un SaaS donde cada empresa ve solo sus datos. |
| **Platform engineering** | Equipo que construye una plataforma interna de autoservicio para los demás equipos. | Un portal donde creas un servicio nuevo con CI, observabilidad y despliegue en 5 min. |
| **Golden path** | Camino recomendado y preparado para hacer algo (plantillas, pipelines). | La plantilla oficial de microservicio en Java con todo configurado. |

### Seguridad y operación

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Zero Trust** | No confiar en nada por estar dentro de la red: verificar siempre cada petición. | Cada llamada entre servicios lleva un token y mTLS. |
| **Defensa en profundidad** | Varias capas de seguridad independientes. | WAF + security groups + IAM + cifrado. |
| **OAuth 2.0** | Estándar para dar a una app permisos limitados sobre recursos, sin compartir la contraseña. | Una app accede a tu Google Drive con tu permiso. |
| **OpenID Connect (OIDC)** | Capa de identidad sobre OAuth 2.0: dice quién es el usuario. | «Iniciar sesión con Google». |
| **JWT** | JSON Web Token: token firmado con datos del usuario que viaja en cada petición. | Authorization: Bearer eyJhbGciOi… |
| **SSO** | Single Sign-On: iniciar sesión una vez y acceder a muchas aplicaciones. | Con el login de la empresa entras al correo, Jira y AWS. |
| **mTLS** | TLS mutuo: cliente y servidor se autentican con certificados. | Los servicios de la mesh se identifican con certificados. |
| **Threat modeling** | Analizar un diseño para encontrar amenazas antes de construirlo. | Sesión STRIDE sobre el diagrama de contenedores. |
| **STRIDE** | Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. | Repudiation: ¿podemos probar quién borró el pedido? → logs de auditoría. |
| **OWASP Top 10** | Lista de los 10 riesgos de seguridad web más importantes. | Inyección SQL y control de acceso roto están en la lista. |
| **Traza distribuida** | Registro del recorrido de una petición por todos los servicios, con un trace ID. | Jaeger muestra que de 900 ms, 700 son en Pagos. |
| **OpenTelemetry** | Estándar abierto para generar y enviar métricas, logs y trazas. | El SDK de OTel en cada servicio envía trazas a Jaeger o Datadog. |
| **SLI, SLO y SLA** | Indicador medido, objetivo interno y acuerdo con el cliente (con penalización). | SLI: % de peticiones OK; SLO: 99,9 %; SLA: 99,5 % o devolvemos dinero. |
| **Error budget** | Margen de fallo permitido por el SLO. | Con SLO 99,9 % tienes ~43 min de fallos al mes. |

### Siglas y jerga

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Trade-off analysis** | Comparar opciones con sus pros y contras frente a los requisitos. | Tabla: monolito vs microservicios puntuada en coste, velocidad y riesgo. |
| **Accidental complexity** | Complejidad que viene de la solución elegida, no del problema. | Usar Kubernetes para una web estática. |
| **Sobreingeniería** | Diseñar algo mucho más complejo de lo que el problema necesita. | CQRS y 12 microservicios para un formulario de contacto. |
| **Gold plating** | Añadir extras que nadie pidió. | Exportar a 8 formatos cuando solo se pidió PDF. |
| **Bikeshedding** | Discutir mucho detalles triviales y poco lo importante. | Una hora debatiendo el nombre de una variable y 5 minutos la base de datos. |
| **Hand-waving** | Explicar algo de forma vaga sin entrar en cómo funciona. | «Y aquí ponemos IA y escala solo». |
| **Blast radius** | Alcance del daño cuando algo falla. | Con cuentas separadas, un error en dev no afecta a pro. |
| **North star** | La visión o arquitectura objetivo hacia la que se avanza. | North star: todos los dominios publicando eventos en Kafka. |
| **Shift left** | Mover pruebas y seguridad a fases más tempranas del desarrollo. | Escanear dependencias en cada PR en vez de antes de la release. |
| **Toil** | Trabajo manual, repetitivo y automatizable que no aporta valor duradero. | Reiniciar a mano el servicio cada noche. |

### Travel tech

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Look-to-book** | Proporción entre búsquedas y reservas. | 1000 búsquedas por cada reserva: hace falta caché. |
| **Cupo (allotment)** | Bloque de habitaciones reservado para un cliente o canal durante un periodo. | 20 habitaciones para un touroperador que libera las no vendidas 7 días antes. |
| **Paridad de tarifas** | Mantener el mismo precio en todos los canales. | La misma habitación no debe costar menos en una OTA que en la web propia. |
| **Revenue management (RMS)** | Gestión de ingresos: fijar el precio óptimo según demanda y ocupación. | El RMS sube la tarifa cuando la ocupación pasa del 85 %. |
| **ADR y RevPAR** | Tarifa media por habitación vendida / ingresos por habitación disponible. | ADR 120 € y ocupación 80 % → RevPAR 96 €. |
| **OpenTravel (mensajes OTA)** | Estándar XML del sector para buscar, reservar y notificar entre sistemas de viajes. | OTA_HotelResNotifRQ avisa al CRS de una reserva nueva. |
| **Banco de camas** | Mayorista que compra y revende habitaciones a agencias y webs. | Hotelbeds es un banco de camas. |
| **PCI-DSS** | Norma de seguridad para tratar datos de tarjetas de pago. | Tokenizar la tarjeta para no guardarla nunca en tus sistemas. |
| **Tokenización** | Sustituir un dato sensible (la tarjeta) por un token sin valor fuera del proveedor. | Guardas tok_8f2a en vez del número de la tarjeta. |
| **Datos maestros (MDM)** | Gestión de los datos de referencia únicos: hoteles, habitaciones, clientes. | El código de habitación DBL-SEA es el mismo en el CRS, el PMS y cada canal. |

### Live de HLD

| Palabra | Qué es | Ejemplo |
|---|---|---|
| **Diagrama de despliegue** | Dónde corre cada pieza: cloud, regiones, zonas, red, balanceadores. | API en contenedores en 2 zonas detrás de un balanceador. |
| **Riesgo y mitigación** | Lo que puede salir mal en tu diseño y qué haces para evitarlo o reducirlo. | Riesgo: el PMS no responde. Mitigación: cola con reintentos. |
| **Timeboxing** | Repartir el tiempo de la sesión en bloques y respetarlos. | 5 min preguntas, 5 no funcionales, 15 diagrama, 5 riesgos… |
| **Fase 2 (roadmap)** | Lo que dejas para más adelante y cómo evolucionaría el diseño. | «En fase 2 añadiría multi-región y personalización». |
