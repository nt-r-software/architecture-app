"""Preguntas tipo test por tema. La PRIMERA opción es la correcta (la app y los exámenes las barajan).

Formato: Q(tema, pregunta, [correcta, mala, mala, mala], explicación)
"""
PREGUNTAS = []


def Q(t, q, o, e):
    assert len(o) == 4, q
    PREGUNTAS.append({"t": t, "q": q, "o": o, "e": e})


# ---------------- Tema 1 ----------------
Q(1, "¿Cuál de estos es un requisito NO funcional?", ["El 99 % de las peticiones responde en menos de 300 ms", "El usuario puede pagar con tarjeta", "El admin puede exportar pedidos a Excel", "El cliente recibe un email al registrarse"], "Los no funcionales dicen cómo de bien: rendimiento, disponibilidad, seguridad… y llevan número.")
Q(1, "¿Qué es un trade-off?", ["Ganar algo a cambio de renunciar a otra cosa", "Un error de diseño que hay que corregir", "Un tipo de base de datos", "Una herramienta para dibujar diagramas"], "Toda decisión de arquitectura tiene uno: la caché da velocidad a cambio de frescura del dato.")
Q(1, "¿Qué contiene un ADR?", ["Contexto, decisión, alternativas y consecuencias", "El código fuente de la decisión", "Solo el diagrama final", "La lista de tareas del sprint"], "Architecture Decision Record: el porqué de una decisión, para quien venga después.")
Q(1, "«Rápido» como requisito es un problema porque…", ["No se puede medir ni comprobar", "Es demasiado exigente", "Solo aplica a bases de datos", "Lo decide siempre el proveedor cloud"], "Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).")
Q(1, "Según la ley de Conway…", ["Los sistemas reflejan la estructura de comunicación de la organización", "Cada 18 meses se duplica la potencia de cómputo", "Añadir gente a un proyecto retrasado lo retrasa más", "Todo sistema tiende al desorden"], "Tres equipos tienden a producir tres componentes. Por eso arquitectura y organización van juntas.")
Q(1, "Ante «diseña una app como Uber», lo PRIMERO es…", ["Preguntar requisitos: usuarios, volumen, qué es crítico", "Dibujar los microservicios", "Elegir la base de datos", "Decir que se hará en Kubernetes"], "Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.")
Q(1, "¿Qué diferencia una decisión de «dos direcciones»?", ["Se puede deshacer barato, así que se decide rápido", "La toman dos personas", "Afecta a dos sistemas", "Necesita dos ADRs"], "Las irreversibles merecen análisis; las reversibles, velocidad.")
Q(1, "Un arquitecto empresarial se centra en…", ["El conjunto de sistemas de toda la empresa y su alineación con la estrategia", "El código de una sola clase", "La configuración de un servidor concreto", "Programar el frontend"], "Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.")
Q(1, "¿Qué es un stakeholder?", ["Cualquier persona o grupo con interés o influencia en el sistema", "Un tipo de servidor", "El jefe de proyecto únicamente", "Un accionista de la empresa proveedora"], "Negocio, usuarios, seguridad, operaciones, legal… todos tienen algo que decir.")
Q(1, "Un proyecto «greenfield» es…", ["Uno que empieza desde cero, sin sistemas previos", "Uno sostenible ecológicamente", "Uno que ya está en producción", "Uno que usa solo software libre"], "Brownfield, en cambio, convive con sistemas existentes.")

# ---------------- Tema 2 ----------------
Q(2, "¿Cuáles son los 4 niveles del modelo C4?", ["Contexto, Contenedores, Componentes, Código", "Cliente, Controlador, Caché, Cola", "Clases, Casos de uso, Capas, Cloud", "Conceptual, Lógico, Físico, Código"], "Como hacer zoom en un mapa: del sistema entero al código.")
Q(2, "En C4, un «contenedor» es…", ["Cualquier cosa desplegable: una app, una BD, una función", "Siempre un contenedor Docker", "Una clase Java", "Un bucket de S3 únicamente"], "No confundir con Docker: es una unidad que se ejecuta o almacena datos.")
Q(2, "Para explicar el orden de llamadas de un login con SSO, usas…", ["Un diagrama de secuencia", "Un diagrama de contexto", "Un diagrama ER", "Un diagrama de despliegue"], "Lo que pasa en el tiempo se cuenta con secuencia.")
Q(2, "¿Qué debería indicar cada flecha de un diagrama de contenedores?", ["Qué hace y con qué protocolo (ej.: «Envía pedidos [HTTPS/JSON]»)", "Solo el color del equipo", "El coste mensual", "Nada, las flechas se explican solas"], "Verbo + protocolo. Y si es síncrona o asíncrona.")
Q(2, "¿A quién va dirigido sobre todo el diagrama de contexto?", ["A todo el mundo, incluido negocio", "Solo a los DBA", "Solo a quien programa la clase", "Al proveedor cloud"], "Es la vista más abstracta: qué es el sistema y con quién habla.")
Q(2, "¿Qué es arc42?", ["Una plantilla de documentación de arquitectura con 12 secciones", "Un lenguaje de programación", "Un servicio de AWS", "Un patrón de microservicios"], "Contexto, restricciones, estrategia, vistas, decisiones, riesgos, glosario…")
Q(2, "Ventaja principal de los «diagramas como código» (Mermaid, PlantUML)…", ["Se versionan en git y se revisan junto al código", "Son más bonitos", "No necesitan leyenda", "Los genera la nube automáticamente"], "Si viven con el código, se actualizan en la misma PR.")
Q(2, "Tu diagrama tiene 40 cajas y nadie lo entiende. ¿Qué haces?", ["Partirlo por niveles y públicos (contexto, contenedores…)", "Añadir más colores", "Hacer la letra más pequeña", "Imprimirlo en A0"], "Mezclar niveles de abstracción es el error más común.")
Q(2, "Un diagrama de despliegue muestra…", ["Dónde se ejecuta cada pieza: red, zonas, servidores, clúster", "El orden de las llamadas", "Las clases y sus métodos", "Las historias de usuario"], "La vista física: VPC, subredes, AZ, balanceador, nodos.")
Q(2, "¿Qué es un diagrama ER?", ["Uno de entidades y relaciones del modelo de datos", "Uno de errores y reintentos", "Uno de eventos y respuestas", "Uno de entornos y regiones"], "Cliente 1—N Pedido: cardinalidades entre entidades.")
Q(2, "¿Por qué es importante la leyenda en un diagrama?", ["Explica qué significan colores, formas y líneas", "Es obligatoria por ley", "Hace que el diagrama pese menos", "Sirve para poner el logo de la empresa"], "Sin leyenda, una línea discontinua puede significar cualquier cosa.")

# ---------------- Tema 3 ----------------
Q(3, "¿Qué buscamos en un buen diseño?", ["Alta cohesión y bajo acoplamiento", "Alto acoplamiento y baja cohesión", "Todo en una sola clase", "Muchas dependencias entre módulos"], "Cada módulo hace una cosa bien y depende poco de los demás.")
Q(3, "La «S» de SOLID significa…", ["Responsabilidad única: un solo motivo para cambiar", "Seguridad ante todo", "Servicios sin estado", "Simplicidad"], "Single Responsibility Principle.")
Q(3, "La «D» de SOLID (inversión de dependencias) dice…", ["Depender de abstracciones, no de implementaciones concretas", "Duplicar código cuando haga falta", "Desplegar a diario", "Documentar cada clase"], "El negocio depende de una interfaz Repositorio, no de PostgreSQL.")
Q(3, "En arquitectura hexagonal, un «puerto» es…", ["Una interfaz por la que el dominio habla con el exterior", "Un puerto TCP", "Un servidor web", "Un contenedor Docker"], "Los adaptadores (REST, SQL, Kafka) implementan los puertos.")
Q(3, "¿Qué consigues con hexagonal / clean architecture?", ["Que el dominio no dependa de frameworks ni de la base de datos", "Que la app vaya más rápido", "Eliminar la necesidad de tests", "Usar solo microservicios"], "Puedes cambiar la BD o probar el negocio sin infraestructura.")
Q(3, "Un «bounded context» en DDD es…", ["Un límite donde un modelo y sus términos tienen un significado único", "El límite de memoria de un servicio", "Una transacción de base de datos", "Una subred privada"], "«Producto» significa cosas distintas en Catálogo y en Almacén.")
Q(3, "¿Cuál es un value object?", ["Dinero(10, EUR): sin identidad e inmutable", "Cliente con id 123", "El repositorio de pedidos", "Un controlador REST"], "Dos Dinero(10, EUR) son iguales; dos clientes con el mismo nombre no.")
Q(3, "Un agregado en DDD es…", ["Un grupo de objetos que se cambia como una unidad consistente", "Una tabla con muchas columnas", "Una consulta SQL con GROUP BY", "Un microservicio"], "Pedido y sus líneas: todo cambio pasa por la raíz (Pedido).")
Q(3, "¿Qué es una capa anticorrupción (ACL)?", ["Un traductor que protege tu modelo del modelo de otro sistema", "Una lista de control de acceso de red", "Un antivirus", "Un firewall de aplicaciones"], "Típica al integrarse con legados.")
Q(3, "YAGNI significa…", ["No construyas lo que todavía no necesitas", "Usa siempre el último framework", "Repite el código si es más rápido", "Haz todo configurable"], "You Aren't Gonna Need It: freno a la sobreingeniería.")
Q(3, "DRY trata sobre…", ["No duplicar conocimiento o reglas de negocio", "No escribir comentarios", "No usar bases de datos", "Desplegar sin pruebas"], "La regla del IVA vive en un sitio. Duplicar código parecido a veces está bien.")
Q(3, "¿Qué es el Event Storming?", ["Un taller con post-its para descubrir eventos y procesos de negocio", "Una tormenta de eventos que tumba Kafka", "Un test de carga", "Un patrón de caché"], "Eventos en naranja, comandos en azul, agregados en amarillo.")
Q(3, "Proponen DDD + CQRS + event sourcing para un CRUD de 3 tablas. Es…", ["Sobreingeniería: la complejidad no se corresponde con el problema", "La única forma correcta", "Obligatorio en la nube", "Lo mínimo recomendable"], "Complejidad accidental. KISS y YAGNI.")

# ---------------- Tema 4 ----------------
Q(4, "¿Qué es un monolito modular?", ["Un único despliegue dividido en módulos con fronteras claras", "Varios microservicios con una BD compartida", "Una app serverless", "Un monolito sin módulos"], "Buen punto de partida para la mayoría de equipos.")
Q(4, "Una característica clave de los microservicios es…", ["Despliegue independiente y datos propios de cada servicio", "Todos comparten la misma base de datos", "Se despliegan siempre juntos", "Están escritos en el mismo lenguaje"], "Database per service y despliegue independiente.")
Q(4, "Si para desplegar Pedidos hay que desplegar a la vez Pagos y Stock, tienes…", ["Un monolito distribuido", "Microservicios bien hechos", "Una arquitectura serverless", "Un sistema event-driven"], "Lo peor de los dos mundos: red y acoplamiento.")
Q(4, "El patrón Strangler Fig sirve para…", ["Migrar un legado poco a poco detrás de una fachada", "Cifrar datos", "Escalar bases de datos", "Hacer pruebas de carga"], "Nunca el big bang rewrite.")
Q(4, "¿Qué hace CQRS?", ["Separa el modelo de escritura del de lectura", "Cifra las consultas", "Replica la base de datos", "Comprime los mensajes"], "Command Query Responsibility Segregation.")
Q(4, "En Event Sourcing, ¿qué se guarda?", ["La secuencia de eventos que cambiaron el estado", "Solo el estado final", "Solo los logs de error", "Una foto diaria de la BD"], "Como un extracto bancario: el saldo se calcula.")
Q(4, "Coreografía vs orquestación: en la coreografía…", ["Cada servicio reacciona a eventos sin un director central", "Un servicio central llama a los demás en orden", "Todo es síncrono", "No hay eventos"], "En orquestación, un componente (ej. Step Functions) dirige.")
Q(4, "Principal inconveniente de serverless (Lambda)…", ["Arranques en frío, límites y dependencia del proveedor", "Tienes que parchear el sistema operativo", "Pagas aunque no se use", "No escala"], "A cambio: cero servidores que gestionar y pago por uso.")
Q(4, "Una startup de 4 personas debería empezar normalmente con…", ["Un monolito (modular) bien estructurado", "20 microservicios", "Una service mesh", "Multi-región activo-activo"], "«Monolith first»: extrae servicios cuando conozcas el dominio.")
Q(4, "¿Qué es SOA?", ["Arquitectura orientada a servicios, a menudo con un bus central (ESB)", "Un tipo de base de datos", "Un protocolo de red", "Un servicio de AWS"], "Precursora de los microservicios, con servicios más grandes y bus central.")
Q(4, "El «blast radius» se reduce…", ["Aislando componentes para que un fallo afecte a menos cosas", "Poniendo todo en un servidor", "Eliminando los backups", "Usando una única cuenta cloud"], "Servicios, cuentas y celdas separadas limitan el daño.")
Q(4, "Una arquitectura orientada a eventos da sobre todo…", ["Desacoplamiento entre productores y consumidores", "Consistencia fuerte inmediata", "Depuración más sencilla", "Menos componentes"], "A cambio, más difícil de seguir: hace falta buena observabilidad.")

# ---------------- Tema 5 ----------------
Q(5, "¿Qué verbo HTTP NO es idempotente?", ["POST", "GET", "PUT", "DELETE"], "Repetir un POST puede crear dos recursos. Se soluciona con Idempotency-Key.")
Q(5, "Código HTTP para «sé quién eres pero no tienes permiso»", ["403", "401", "404", "500"], "401 = no autenticado; 403 = autenticado sin permiso.")
Q(5, "¿Para qué sirve una DLQ?", ["Guardar los mensajes que fallan repetidamente para revisarlos", "Acelerar la cola principal", "Cifrar mensajes", "Borrar mensajes antiguos"], "Evita que un mensaje veneno bloquee la cola. Ponle alarma.")
Q(5, "Con entrega «at-least-once», el consumidor debe ser…", ["Idempotente", "Síncrono", "Stateless obligatoriamente", "Escrito en Java"], "El mismo mensaje puede llegar dos veces.")
Q(5, "¿Qué es una saga?", ["Una transacción larga en pasos locales con compensaciones", "Un log de errores", "Un tipo de base de datos", "Un framework de frontend"], "Si falla el cobro, se libera el stock (compensación).")
Q(5, "El patrón outbox resuelve…", ["Guardar un cambio y publicar su evento sin perder ninguno (dual write)", "La autenticación entre servicios", "El cacheo de consultas", "El versionado de APIs"], "Evento y cambio en la misma transacción; otro proceso publica.")
Q(5, "¿Cuándo encaja mejor gRPC?", ["Comunicación interna entre servicios, rápida y tipada", "APIs públicas para navegadores sin proxy", "Enviar emails", "Guardar ficheros"], "Protobuf + HTTP/2: rápido y con contrato fuerte.")
Q(5, "¿Qué ventaja da GraphQL?", ["El cliente pide exactamente los campos que necesita", "Es siempre más rápido que REST", "No necesita servidor", "Sustituye a la base de datos"], "Útil con muchos clientes distintos (web, móvil).")
Q(5, "Kafka se diferencia de una cola clásica en que…", ["Es un log: los mensajes se conservan y se pueden releer", "Borra el mensaje al leerlo", "Solo admite un consumidor", "No ordena los mensajes"], "Retención configurable y varios grupos de consumidores.")
Q(5, "¿Qué hace un API Gateway?", ["Punto de entrada: autenticación, rate limiting y enrutado", "Guarda los datos de la API", "Compila el código", "Hace backups"], "Kong, Amazon API Gateway, Apigee…")
Q(5, "Un «breaking change» en una API es…", ["Un cambio que rompe a los clientes existentes", "Un parche de seguridad", "Una mejora de rendimiento", "Un cambio en los logs"], "Quitar o renombrar un campo. Requiere nueva versión.")
Q(5, "En Black Friday el envío de emails (síncrono) tumba el checkout. Solución…", ["Pasar el envío de emails a una cola asíncrona", "Quitar los emails", "Escalar verticalmente el servidor de email", "Aumentar el timeout a 60 s"], "Lo no crítico, asíncrono: el checkout no debe depender del email.")
Q(5, "¿Qué es un BFF?", ["Un backend a medida para cada tipo de frontend", "Un framework de frontend", "Un tipo de base de datos", "Una herramienta de monitorización"], "Backend for Frontend: uno para móvil, otro para web.")

# ---------------- Tema 6 ----------------
Q(6, "El teorema CAP dice que, ante una partición de red…", ["Hay que elegir entre consistencia y disponibilidad", "Se pierden todos los datos", "Hay que elegir entre SQL y NoSQL", "El sistema siempre se cae"], "Con red partida: o respondes (A) o respondes bien (C).")
Q(6, "¿Qué significa la «A» de ACID?", ["Atomicidad: todo o nada", "Disponibilidad", "Autenticación", "Asincronía"], "Atomicidad, Consistencia, Aislamiento, Durabilidad.")
Q(6, "Consistencia eventual significa…", ["Todos verán el mismo dato, pero no necesariamente al instante", "Los datos nunca son consistentes", "Solo hay consistencia en eventos", "Se pierde un dato de vez en cuando"], "Aceptable para likes; no para saldos.")
Q(6, "¿Para qué sirve una réplica de lectura?", ["Repartir las consultas de lectura y descargar la primaria", "Aceptar más escrituras", "Cifrar los datos", "Hacer de caché del navegador"], "Ojo con el retraso de replicación.")
Q(6, "Una «partición caliente» es…", ["Una partición que recibe mucho más tráfico que las demás", "Un disco que se sobrecalienta", "Una tabla en memoria", "Una partición cifrada"], "Elige bien la clave de partición.")
Q(6, "En el patrón cache-aside…", ["La app mira la caché; si no está, lee la BD y la guarda en caché", "La BD escribe en la caché sola", "La caché sustituye a la BD", "Nunca se invalida la caché"], "El patrón de caché más habitual.")
Q(6, "¿Por qué toda caché debe tener TTL?", ["Para que los datos caduquen y no se sirvan obsoletos para siempre", "Para que ocupe más memoria", "Porque lo exige el RGPD", "Para cifrarlos"], "Una caché sin TTL es un bug esperando.")
Q(6, "En NoSQL (ej. DynamoDB) el modelo se diseña a partir de…", ["Los patrones de acceso (qué consultas se harán)", "La normalización a tercera forma normal", "El diagrama de clases", "El tamaño del disco"], "Modelas para las consultas.")
Q(6, "OLTP frente a OLAP…", ["OLTP: operaciones del día a día; OLAP: análisis de grandes volúmenes", "OLTP es NoSQL y OLAP es SQL", "Son lo mismo", "OLAP es para transacciones bancarias"], "No hagas informes pesados sobre la BD de producción.")
Q(6, "¿Qué hace el sharding?", ["Reparte los datos entre varios servidores según una clave", "Copia la BD entera en otro servidor", "Comprime las tablas", "Borra datos antiguos"], "Escala escrituras horizontalmente.")
Q(6, "¿Qué es CDC (Change Data Capture)?", ["Capturar los cambios de una BD y emitirlos como eventos", "Un tipo de caché", "Un control de calidad del código", "Una copia de seguridad diaria"], "Debezium lee el log de la BD y publica en Kafka.")
Q(6, "Un usuario cambia su nombre y al recargar ve el antiguo. Causa probable…", ["Lectura desde una réplica con retraso o caché sin invalidar", "El usuario no guardó", "La base de datos es NoSQL", "Falta un índice"], "Read-your-writes: tras escribir, lee de la primaria.")

# ---------------- Tema 7 ----------------
Q(7, "Escalar horizontalmente es…", ["Añadir más instancias iguales", "Poner más RAM a la misma máquina", "Reescribir la app", "Cambiar de región"], "Scale out. Exige servicios sin estado.")
Q(7, "¿Por qué se mira el p99 y no la media de latencia?", ["Porque la media esconde las peticiones más lentas", "Porque es más fácil de calcular", "Porque lo exige AWS", "Porque la media siempre es mayor"], "El 1 % más lento son usuarios reales enfadados.")
Q(7, "¿Qué hace un circuit breaker?", ["Deja de llamar temporalmente a un servicio que falla", "Corta la luz del servidor", "Cifra el tráfico", "Reinicia la base de datos"], "Evita fallos en cascada y da un fallback.")
Q(7, "¿Para qué se añade jitter a los reintentos?", ["Para que los clientes no reintenten todos a la vez", "Para que los reintentos sean más rápidos", "Para cifrar las peticiones", "Para ahorrar memoria"], "Evita la estampida (thundering herd).")
Q(7, "Al pasar a 4 instancias los usuarios pierden la sesión. Causa…", ["La sesión se guarda en la memoria de cada instancia", "El balanceador está roto", "Falta CPU", "La base de datos es lenta"], "Llévala a Redis o usa tokens: servicio stateless.")
Q(7, "RPO significa…", ["Cuántos datos (en tiempo) puedes permitirte perder", "Cuánto tardas en recuperarte", "Peticiones por segundo", "Coste por hora"], "RTO es el tiempo de recuperación.")
Q(7, "99,9 % de disponibilidad anual equivale aproximadamente a…", ["8,7 horas de caída al año", "52 minutos al año", "3,6 días al año", "5 minutos al año"], "99,99 % ≈ 52 min; 99 % ≈ 3,65 días.")
Q(7, "¿Qué es un SPOF?", ["Un componente que si falla, tumba todo el sistema", "Un tipo de balanceador", "Una prueba de rendimiento", "Una política de seguridad"], "Single Point of Failure. Se elimina con redundancia.")
Q(7, "La estrategia de DR más barata (y con más RTO) es…", ["Backup & restore", "Multi-región activo-activo", "Warm standby", "Pilot light"], "Orden de coste: backup & restore < pilot light < warm standby < activo-activo.")
Q(7, "El patrón bulkhead consiste en…", ["Aislar recursos para que un fallo no afecte a todo", "Comprimir datos", "Unir servicios en uno", "Cachear en el navegador"], "Como los compartimentos estancos de un barco.")
Q(7, "10 millones de peticiones al día son aproximadamente…", ["Unas 115 peticiones por segundo de media", "10 000 por segundo", "1 por segundo", "1 millón por segundo"], "Un día ≈ 86 400 s. Y para el pico, multiplica.")
Q(7, "Degradación elegante significa…", ["Seguir dando lo principal aunque falle algo secundario", "Que el sistema se apague poco a poco", "Bajar la calidad de las imágenes siempre", "Quitar funcionalidades cada versión"], "Sin recomendaciones, la tienda sigue vendiendo.")
Q(7, "¿Qué es chaos engineering?", ["Provocar fallos controlados para comprobar que el sistema resiste", "Programar sin planificación", "Borrar datos al azar en producción sin control", "Un patrón de base de datos"], "Game days, Chaos Monkey, AWS Fault Injection Service.")

# ---------------- Tema 8 ----------------
Q(8, "¿Cuántos pilares tiene AWS Well-Architected?", ["6", "4", "5", "10"], "Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, costes y sostenibilidad.")
Q(8, "¿Cuál NO es un pilar de Well-Architected?", ["Portabilidad", "Fiabilidad", "Sostenibilidad", "Optimización de costes"], "La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.")
Q(8, "Una zona de disponibilidad (AZ) es…", ["Uno o más centros de datos aislados dentro de una región", "Un país", "Una cuenta de AWS", "Una subred pública"], "Diseña multi-AZ siempre.")
Q(8, "Según el modelo de responsabilidad compartida, ¿quién parchea el SO de una EC2?", ["Tú (el cliente)", "AWS", "Nadie, no hace falta", "El fabricante del hardware"], "AWS asegura la nube; tú lo que pones en ella.")
Q(8, "«Lift-and-shift» es…", ["Migrar a la nube tal cual, sin rediseñar", "Rediseñar todo como microservicios", "Eliminar la aplicación", "Comprar un SaaS"], "Rehost, una de las 7 R.")
Q(8, "¿Para qué sirve una landing zone multi-cuenta?", ["Aislar entornos y equipos con gobierno, seguridad y costes separados", "Pagar menos impuestos", "Tener más regiones", "Evitar usar IAM"], "Organizations, Control Tower, SCPs.")
Q(8, "¿Qué es una SCP?", ["Una política que limita lo que pueden hacer las cuentas de una organización", "Un tipo de instancia", "Un protocolo de red", "Un servicio de colas"], "Service Control Policy: ej. prohibir regiones fuera de la UE.")
Q(8, "¿Qué significa «pets vs cattle»?", ["Servidores únicos cuidados a mano frente a servidores iguales y reemplazables", "Bases de datos SQL frente a NoSQL", "Producción frente a desarrollo", "Costes fijos frente a variables"], "En la nube, ganado: si falla, se reemplaza.")
Q(8, "Coste silencioso típico en AWS que conviene vigilar…", ["NAT Gateway y transferencia de datos", "Los usuarios de IAM", "Las etiquetas", "Los security groups"], "~32 $/mes por NAT más el tráfico procesado.")
Q(8, "¿Qué es el vendor lock-in?", ["Dependencia de un proveedor que hace caro cambiar", "Un candado de seguridad", "Un contrato de soporte", "Un tipo de cifrado"], "Se acepta a cambio de velocidad; se mitiga donde importa.")
Q(8, "De más control a menos gestión, el orden es…", ["EC2 → contenedores (ECS/EKS) → Lambda", "Lambda → EC2 → contenedores", "Contenedores → Lambda → EC2", "Todos dan el mismo control"], "Más gestionado = menos trabajo operativo y menos control.")
Q(8, "¿Qué es FinOps?", ["Gestionar y optimizar el coste de la nube entre técnicos y finanzas", "Un servicio de contabilidad de AWS", "Un lenguaje de programación financiero", "Un tipo de base de datos"], "Etiquetas, presupuestos, rightsizing, Savings Plans.")

# ---------------- Tema 9 ----------------
Q(9, "Autenticación vs autorización…", ["Quién eres vs qué puedes hacer", "Qué puedes hacer vs quién eres", "Son lo mismo", "Contraseña vs usuario"], "Primero te identificas; luego se comprueban tus permisos.")
Q(9, "Un JWT…", ["Está firmado, pero cualquiera puede leer su contenido", "Está siempre cifrado", "Guarda la contraseña del usuario", "Solo funciona en AWS"], "Nunca metas secretos en un JWT.")
Q(9, "OpenID Connect añade a OAuth 2.0…", ["Identidad: saber quién es el usuario", "Cifrado de discos", "Colas de mensajes", "Balanceo de carga"], "OAuth autoriza; OIDC autentica.")
Q(9, "¿Qué es Zero Trust?", ["No confiar por estar dentro de la red: verificar cada petición", "No confiar en ningún proveedor cloud", "No usar contraseñas", "Desconectar internet"], "Cada llamada se autentica y autoriza.")
Q(9, "¿Qué significa la «S» de STRIDE?", ["Spoofing (suplantación)", "Security", "SQL injection", "Scaling"], "Spoofing, Tampering, Repudiation, Information disclosure, DoS, Elevation of privilege.")
Q(9, "Los tres pilares de la observabilidad son…", ["Métricas, logs y trazas", "CPU, RAM y disco", "Dev, pre y pro", "Alertas, dashboards y emails"], "OpenTelemetry cubre los tres.")
Q(9, "¿Para qué sirve una traza distribuida?", ["Seguir una petición a través de todos los servicios", "Hacer backups", "Cifrar el tráfico", "Contar usuarios"], "Con un trace ID propagado de servicio en servicio.")
Q(9, "Una fitness function es…", ["Un test automático que comprueba una característica de arquitectura", "Una función Lambda de gimnasio", "Un indicador de rendimiento del equipo", "Una métrica de CPU"], "Ej.: ArchUnit falla si el dominio importa la BD.")
Q(9, "Encuentran una clave de AWS en GitHub. Lo primero…", ["Revocarla y rotarla inmediatamente", "Borrar el commit y olvidarlo", "Hacer el repo privado", "Esperar a ver si alguien la usa"], "Luego CloudTrail, escáner de secretos y OIDC en vez de claves.")
Q(9, "SLO vs SLA…", ["SLO es el objetivo interno; SLA el acuerdo con el cliente con penalización", "Son lo mismo", "SLA es interno y SLO externo", "SLO mide coste y SLA latencia"], "El SLO suele ser más exigente que el SLA.")
Q(9, "La deuda técnica…", ["Son atajos que habrá que pagar después con trabajo extra", "Es el dinero que se debe al proveedor", "Son bugs de seguridad únicamente", "Es el coste de las licencias"], "Se registra, se prioriza y se paga poco a poco.")
Q(9, "Mínimo privilegio significa…", ["Dar solo los permisos imprescindibles", "Dar permisos de admin para no bloquear", "Quitar todos los permisos", "Usar un único usuario para todo"], "Reduce el daño si una credencial se filtra.")

# ---------------- Tema 10 ----------------
Q(10, "Primer paso en una entrevista de diseño de sistemas…", ["Aclarar requisitos funcionales y no funcionales", "Dibujar los microservicios", "Elegir la base de datos", "Escribir código"], "Y acotar el alcance.")
Q(10, "¿Para qué se hacen estimaciones (back-of-the-envelope)?", ["Para dimensionar: peticiones/s, almacenamiento, ancho de banda", "Para calcular el sueldo", "Para impresionar con matemáticas", "No sirven para nada"], "Los números guían decisiones: ¿hace falta sharding?, ¿caché?")
Q(10, "¿Qué significa STAR en las preguntas de experiencia?", ["Situación, Tarea, Acción, Resultado", "Sistema, Tiempo, Arquitectura, Riesgo", "Seguridad, Test, API, Red", "Start, Test, Apply, Review"], "Con números en el resultado.")
Q(10, "Te preguntan algo que no sabes. Lo mejor es…", ["Decirlo y razonar en voz alta desde principios", "Inventarte una respuesta segura", "Cambiar de tema", "Quedarte en silencio"], "Inventar se nota; razonar puntúa.")
Q(10, "«¿Y si hay 100 veces más tráfico?» te están pidiendo…", ["Identificar cuellos de botella y cómo escalar", "Que reduzcas los requisitos", "Que cambies de proveedor cloud", "Que digas que no es posible"], "Caché, réplicas, sharding, colas, CDN… con sus trade-offs.")
Q(10, "¿Cómo cierras un diseño en la entrevista?", ["Resumes decisiones, trade-offs y qué mejorarías con más tiempo", "Dices «y ya está»", "Pides la siguiente pregunta", "Borras la pizarra"], "Demuestra que priorizas y conoces los límites de tu diseño.")
Q(10, "En un acortador de URLs, ¿qué domina normalmente?", ["Las lecturas (redirecciones) sobre las escrituras", "Las escrituras sobre las lecturas", "Los pagos", "Las subidas de vídeo"], "Ratio lectura/escritura alto → caché y réplicas.")
Q(10, "Para «dar el pego» con la jerga, lo importante es…", ["Usar cada término solo si sabes explicarlo con un ejemplo", "Usar el máximo de siglas posible", "Hablar solo en inglés", "Evitar cualquier término técnico"], "La jerga sin fondo se detecta en la segunda pregunta.")

# ---------------- Tema 11 ----------------
Q(11, "¿Qué sistema tiene el inventario y las reservas de TODA la cadena?", ["CRS", "PMS", "GDS", "CRM"], "El PMS es de cada hotel; el CRS es central.")
Q(11, "¿Qué es ARI?", ["Disponibilidad, tarifas e inventario que se publican a los canales", "Un tipo de base de datos", "Un protocolo de pagos", "Un informe de ocupación"], "Availability, Rates and Inventory.")
Q(11, "¿Para qué sirve un channel manager?", ["Repartir ARI a las OTAs y recibir sus reservas", "Gestionar el check-in", "Cobrar con tarjeta", "Calcular las nóminas"], "Una sola integración en vez de una por OTA.")
Q(11, "Look-to-book de 1000:1 significa que…", ["Hay 1000 búsquedas por cada reserva: necesitas caché", "Hay 1000 reservas por búsqueda", "Hay 1000 hoteles", "La web tarda 1000 ms"], "Las búsquedas no deben ir contra el CRS directamente.")
Q(11, "¿Cuál es la causa típica del overbooking entre canales?", ["ARI desactualizado: un canal vende lo que ya no está libre", "Demasiada caché en el navegador", "Usar REST en vez de SOAP", "Tener muchas habitaciones"], "Sincronización rápida del inventario y descuento atómico en el CRS.")
Q(11, "Amadeus, Sabre y Travelport son…", ["GDS", "OTAs", "PMS", "Pasarelas de pago"], "Conectan con agencias de viaje de todo el mundo.")
Q(11, "RevPAR es…", ["Ingresos por habitación disponible (ocupación × ADR)", "El precio máximo de una habitación", "El número de reservas por día", "Un sistema de reservas"], "Métrica clave del revenue management.")
Q(11, "Para cumplir PCI-DSS con menos esfuerzo se suele…", ["Tokenizar la tarjeta con el proveedor de pagos y no guardarla", "Guardar la tarjeta cifrada en la BD de reservas", "Pedir la tarjeta por email", "Guardar solo el CVV"], "Si no tocas tarjetas, el alcance de PCI se reduce mucho.")
Q(11, "El estándar XML del sector para mensajes de reservas es…", ["OpenTravel (mensajes OTA_…)", "GraphQL", "AsyncAPI", "UML"], "OTA_HotelAvailRQ, OTA_HotelResNotifRQ…")
Q(11, "Para migrar el PMS de cientos de hoteles conviene…", ["Oleadas hotel a hotel con una capa anticorrupción (Strangler Fig)", "Cambiarlo todo el mismo día en agosto", "Mantener los dos para siempre sin sincronizar", "Reescribirlo desde cero sin legado"], "Incremental y fuera de temporada alta.")

# ---------------- Tema 12 ----------------
Q(12, "¿Qué es un HLD?", ["El diseño de alto nivel: piezas, comunicaciones, datos y no funcionales", "El código fuente de la solución", "Un tipo de base de datos", "El plan de pruebas"], "High-Level Design. El detalle (clases, tablas) es el LLD.")
Q(12, "¿Qué haces en los primeros minutos de un live de HLD?", ["Preguntas aclaratorias y apuntar supuestos", "Dibujar microservicios directamente", "Elegir el lenguaje de programación", "Escribir código"], "Diseñar sin entender el problema es el error número uno.")
Q(12, "En un HLD, ¿qué NO hace falta?", ["El detalle de cada clase y método", "Los requisitos no funcionales", "Los sistemas externos", "Los riesgos"], "Eso es LLD.")
Q(12, "Si te falta un dato (por ejemplo, el volumen), lo mejor es…", ["Hacer un supuesto explícito y seguir", "Parar hasta que te lo den", "Ignorarlo", "Inventarlo sin decirlo"], "«Voy a asumir X; si cambia, ajusto esta parte».")
Q(12, "¿Qué valora más el entrevistador en un live?", ["Cómo razonas y explicas los trade-offs", "Que uses muchas tecnologías", "Que el diagrama quede bonito", "Que no hagas preguntas"], "Por eso hay que pensar en voz alta.")
Q(12, "Te preguntan por una tecnología que no conoces. ¿Qué haces?", ["Lo reconoces y razonas desde el problema que resolverías", "Te lo inventas", "Cambias de tema", "Dices que no hace falta"], "La honestidad con razonamiento puntúa; inventar se detecta.")
Q(12, "Quedan 10 minutos y solo tienes cajas. ¿Qué priorizas?", ["No funcionales, seguridad, riesgos y un resumen de decisiones", "Dibujar más cajas", "Hablar del lenguaje de programación", "Empezar de cero"], "Un diseño completo a alto nivel gana a uno perfecto a medias.")
Q(12, "Una flecha bien dibujada en un HLD lleva…", ["Verbo y protocolo: «envía reserva (HTTPS)»", "Solo una línea", "El nombre del desarrollador", "El coste en euros"], "Así se entiende quién llama a quién y cómo.")
Q(12, "Te cambian un requisito a mitad del live. Lo correcto es…", ["Repetirlo, decir qué piezas cambian y qué cuesta", "Quejarte", "Ignorarlo", "Rehacer todo en silencio"], "Evalúan cómo adaptas el diseño.")
Q(12, "¿Cómo cierras un live de HLD?", ["Resumen: problema, solución, decisiones clave, riesgos y fase 2", "«Pues eso es todo»", "Borrando la pizarra", "Pidiendo el resultado"], "Cierre en 4 frases y preguntas al entrevistador.")

