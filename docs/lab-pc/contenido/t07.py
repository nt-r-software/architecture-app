# Tema 7. Escalabilidad, rendimiento y resiliencia
T = dict(
    lecciones=[
        L(0, "Vertical vs horizontal", "Vertical: máquina más grande (rápido, con techo, sigue siendo un SPOF). Horizontal: más máquinas iguales detrás de un balanceador (sin techo práctico, exige servicios sin estado)."),
        L(0, "Stateless", "Ninguna instancia guarda nada propio entre peticiones: la sesión va en un token (JWT) o en Redis, los ficheros en S3. Así cualquier instancia atiende cualquier petición y el autoescalado funciona."),
        L(0, "Disponibilidad en números", "99 % = 3,65 días caído al año. 99,9 % = 8,76 h. 99,95 % = 4,4 h. 99,99 % = 52,6 min. Si dos piezas en serie tienen 99,9 %, el conjunto tiene 99,8 %.",
          code="Disponibilidad en serie = 0,999 × 0,999 ≈ 0,998\nEn paralelo (2 réplicas) = 1 − 0,001² ≈ 0,999999"),
        L(1, "Percentiles", "La media engaña. p50 = la mitad tarda menos; p95 y p99 = la experiencia de los más lentos. Los SLO de latencia se escriben en percentiles."),
        L(1, "Timeouts y reintentos", "Toda llamada remota con timeout (más corto que el de quien te llama). Reintentos solo en errores transitorios, con backoff exponencial y jitter, y solo si la operación es idempotente.",
          ojo="Reintentos en cada capa se multiplican: 3 capas × 3 reintentos = 27 llamadas al pobre servicio de abajo."),
        L(1, "Circuit breaker", "Cerrado (todo normal) → abierto tras N fallos (no se llama, se responde con fallback) → semiabierto (prueba alguna llamada) → cerrado si va bien. Resilience4j en Java."),
        L(1, "Bulkhead y rate limiting", "Bulkhead: pools separados para que una dependencia lenta no se coma todos los hilos. Rate limiting: proteger tu servicio (y a tus socios) de picos y bots, devolviendo 429."),
        L(2, "Estimaciones de capacidad", "Usuarios activos × acciones/día ÷ 86 400 = peticiones/s de media; × factor de pico (3-10). Almacenamiento = registros/día × tamaño × días. Redondea y dilo en voz alta.",
          code="1 M búsquedas/día ÷ 86 400 ≈ 12 /s de media\nPico de campaña ×20 ≈ 240 /s\n10 000 reservas/día × 2 KB × 365 × 5 ≈ 36 GB"),
        L(2, "Colas como amortiguador", "Cuando entra más de lo que puedes procesar, una cola absorbe el pico y los workers van a su ritmo (load leveling). Útil para emails, facturas, sincronizaciones con canales."),
        L(2, "Estrategias de DR", "Backup & restore (horas, barato), pilot light (BD replicada, cómputo apagado), warm standby (copia reducida encendida), activo-activo multi-región (segundos, caro). Se elige con RTO, RPO y coste."),
        L(3, "Arquitectura por celdas", "Copias independientes del sistema, cada una para un grupo de clientes o mercados. Un fallo o un mal despliegue afecta a una celda, no a todos. Shuffle sharding reduce aún más el impacto."),
        L(3, "Chaos engineering y game days", "Hipótesis («si cae una AZ, seguimos vendiendo»), experimento controlado (AWS Fault Injection Service), medir y aprender. Empieza en preproducción y con radio de impacto pequeño."),
    ],
    labs=[
        LAB("t7-capacidad", "Cálculo servilleta de una campaña", "Dimensionar la web de reservas para una campaña de ofertas.", 25, [
            P("Supón 3 M visitas el día de la campaña, 15 búsquedas por visita, 1 % reserva."),
            P("Calcula búsquedas/s de media y en el pico (concentrado en 2 horas).", "3 M × 15 = 45 M búsquedas/día\nPico: 50 % en 2 h ≈ 22,5 M ÷ 7 200 s ≈ 3 100 /s"),
            P("Calcula reservas/s en el pico."),
            P("Decide qué va a caché, qué al inventario y cuántas instancias necesitas si una aguanta 200 búsquedas/s.", ok="Números que justifican caché, autoescalado y colas."),
        ]),
        LAB("t7-ha", "Mata una AZ (en papel y en tu lab)", "Razonar el fallo de una zona de disponibilidad.", 30, [
            P("Abre el diagrama de despliegue de terraform/aws de tu lab (ALB + ASG multi-AZ)."),
            P("Escribe qué pasa minuto a minuto si cae la AZ a: balanceador, instancias, base de datos."),
            P("Identifica cualquier SPOF que quede."),
            P("Si tienes cuenta en el Free plan: aplica, termina una instancia y mira cómo la repone el ASG; luego terraform destroy.", "terraform apply -var alta_disponibilidad=true\nterraform destroy", ok="Sabes contar la autocuración con tu propio ejemplo."),
        ]),
    ],
    retos=[
        R("¿Cuántas horas de caída al año permite un 99,9 %? (aprox.)", [r"^8([.,]7\d*)?( ?h.*)?$|^8[.,]76", r"^9 ?h"], "8,76 h"),
        R("Patrón que deja de llamar a un servicio que falla y responde con un plan B (en inglés):", [r"circuit ?breaker"], "circuit breaker"),
        R("Aleatoriedad que se añade a las esperas entre reintentos:", [r"jitter"], "jitter"),
        R("Pieza que si cae tumba todo el sistema (siglas):", [r"spof", r"single point of failure"], "SPOF"),
        R("Datos que puedes perder, medidos en tiempo (siglas):", [r"\brpo\b"], "RPO"),
    ],
    averias=[
        A("Al caer el servicio de pagos, también caen las búsquedas de habitaciones.", ["Timeouts, circuit breaker y bulkhead para que una dependencia no se coma todos los hilos", "Escalar pagos verticalmente", "Reiniciar todo", "Quitar los pagos"], 0,
          "Fallo en cascada: aislar dependencias."),
        A("Tras 10 minutos caído, el CRS vuelve y se cae otra vez en segundos.", ["Thundering herd: backoff con jitter y arranque gradual con rate limiting", "Subir el timeout", "Más memoria", "Desactivar los health checks"], 0,
          "Todos reintentan a la vez cuando vuelve."),
        A("La latencia media es 200 ms pero los usuarios se quejan de lentitud.", ["Mirar p95/p99 y qué peticiones forman la cola lenta", "La media está bien, ignorarlo", "Comprar más CPU", "Bajar los logs"], 0,
          "La media esconde la cola larga."),
    ],
    preguntas=[
        Q("Dos componentes en serie con 99,9 % cada uno dan, aproximadamente…", ["99,8 %", "99,9 %", "99,99 %", "100 %"], "Se multiplican: 0,999 × 0,999."),
        Q("¿Cuándo es seguro reintentar automáticamente?", ["En errores transitorios y si la operación es idempotente", "Siempre", "Nunca", "Solo en errores 400"], "Un 400 no se arregla reintentando."),
        Q("Load leveling con colas sirve para…", ["Absorber picos y procesar a ritmo constante", "Cifrar mensajes", "Reducir la latencia de cada petición", "Eliminar la base de datos"], "El trabajo no urgente espera en la cola."),
    ],
)
