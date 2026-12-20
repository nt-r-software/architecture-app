# Tema 9. Seguridad, observabilidad y arquitectura evolutiva
T = dict(
    lecciones=[
        L(0, "Autenticación y autorización", "Autenticación: quién eres (login, MFA). Autorización: qué puedes hacer (roles, permisos, ¿es tu reserva?). Fallar en autorización es el riesgo número 1 de OWASP: control de acceso roto."),
        L(0, "Mínimo privilegio y defensa en profundidad", "Cada identidad con lo justo. Varias capas: WAF, red privada, security groups, IAM, cifrado, auditoría. Si una falla, la siguiente para el ataque."),
        L(0, "Los 3 pilares de la observabilidad", "Métricas (números en el tiempo), logs (eventos con detalle) y trazas (el recorrido de una petición). Con OpenTelemetry instrumentas una vez y envías a Grafana, Datadog, Dynatrace o X-Ray."),
        L(1, "OAuth 2.0, OIDC y JWT", "OIDC: login (quién eres). OAuth 2.0: permisos para una app. El access token suele ser un JWT firmado: cabecera, datos (sub, exp, scope) y firma. Se valida la firma y la caducidad en cada servicio.",
          code="GET /reservas/123\nAuthorization: Bearer eyJhbGciOiJSUzI1NiJ9.eyJzdWIiOiI0MiIsInNjb3BlIjoicmVzZXJ2YXMifQ.firma",
          ojo="Un JWT se puede leer en jwt.io: nunca metas datos secretos en él."),
        L(1, "Secretos y cifrado", "Secretos en Secrets Manager o Vault, rotados. Nada de claves en el código ni en variables de CI: OIDC entre GitHub y AWS. TLS en tránsito y KMS en reposo. Tarjetas: tokenizadas, nunca en tus BDs (PCI-DSS)."),
        L(1, "SLI, SLO y error budget", "SLI: lo que mides (% de reservas OK, p99 de búsqueda). SLO: el objetivo (99,9 %). Error budget: lo que te sobra (43 min/mes). Si se gasta, se frena la entrega de features y se estabiliza."),
        L(2, "Threat modeling con STRIDE", "Sobre el diagrama de flujo de datos, por cada elemento: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. Cada amenaza, su mitigación y su dueño."),
        L(2, "Trazas distribuidas", "Cada petición lleva un trace ID (cabecera traceparent de W3C) que pasa de servicio en servicio, incluso por colas. Así ves dónde se van los 8 segundos.",
          code="traceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"),
        L(2, "Fitness functions", "Reglas de arquitectura comprobadas en CI: el dominio no importa infraestructura (ArchUnit), ninguna dependencia con vulnerabilidad crítica (Trivy), p99 bajo umbral en pruebas de carga, nada de ciclos entre módulos."),
        L(3, "Deuda técnica con negocio", "Registro de deuda con impacto (riesgo, coste de cambio), priorizada junto al roadmap. Un porcentaje fijo de cada sprint para pagarla. Cuéntalo en euros o en tiempo de entrega, no en «código feo»."),
        L(3, "Radar tecnológico y RFCs", "Radar: adoptar, probar, evaluar, evitar. RFC: propuesta escrita abierta a comentarios antes de decidir. Juntos dan coherencia a muchos equipos sin un arquitecto que lo apruebe todo."),
    ],
    labs=[
        LAB("t9-stride", "Threat model de la API de reservas", "Aplicar STRIDE a un diagrama real.", 35, [
            P("Dibuja el flujo: App → API Gateway → API Reservas → BD y → Pasarela de pago."),
            P("Para cada letra de STRIDE escribe una amenaza concreta.", "S: token robado reutilizado\nT: precio modificado en la petición\nR: nadie sabe quién canceló\nI: ver reservas de otro cliente\nD: bots de búsqueda\nE: cliente llama a /admin"),
            P("Escribe una mitigación y un dueño para cada amenaza."),
            P("Marca las 3 de mayor riesgo.", ok="Tienes un threat model que puedes enseñar."),
        ]),
        LAB("t9-trazas", "Sigue una petición en tu lab", "Ver trazas distribuidas funcionando.", 20, [
            P("Arranca el lab local.", "cd local\ndocker compose up -d --build"),
            P("Haz unas peticiones a la app y abre Jaeger en http://localhost:16686."),
            P("Busca la traza más lenta y anota qué tramo (span) consume más tiempo."),
            P("Apaga todo.", "docker compose down -v", ok="Sabes explicar trace, span y propagación de contexto."),
        ]),
    ],
    retos=[
        R("Modelo de amenazas en 6 categorías (siglas):", [r"stride"], "STRIDE"),
        R("Capa de identidad sobre OAuth 2.0 (siglas):", [r"\boidc\b", r"openid ?connect"], "OIDC"),
        R("Margen de fallos que permite un SLO (en inglés):", [r"error ?budget"], "error budget"),
        R("Estándar abierto para métricas, logs y trazas:", [r"open ?telemetry", r"\botel\b"], "OpenTelemetry"),
        R("Principio de dar solo los permisos imprescindibles:", [r"minimo privilegio", r"least privilege"], "mínimo privilegio"),
    ],
    averias=[
        A("Un cliente cambia el id en la URL y ve la reserva de otra persona.", ["Comprobar en el servidor que la reserva pertenece al usuario del token", "Ocultar el id en la URL", "Usar ids más largos y ya", "Cifrar el JSON"], 0,
          "Control de acceso roto (IDOR): la autorización se comprueba en el servidor siempre."),
        A("Las alertas saltan 200 veces al día y el equipo ya no las mira.", ["Alertar por síntomas de SLO (burn rate), no por cada métrica", "Silenciar todas", "Añadir más alertas", "Mandarlas a un canal que nadie lee"], 0,
          "Fatiga de alertas: alerta sobre lo que afecta al usuario."),
        A("Auditoría pregunta quién canceló 300 reservas el domingo.", ["Logs de auditoría inmutables con usuario, acción y hora", "Preguntar en el chat", "Revisar las métricas de CPU", "No se puede saber"], 0,
          "Repudio (la R de STRIDE): trazabilidad de acciones."),
    ],
    preguntas=[
        Q("¿Qué se valida en cada servicio al recibir un JWT?", ["Firma, caducidad, emisor y audiencia", "Solo que exista", "El color del token", "Nada si viene de dentro"], "Zero Trust: verificar siempre."),
        Q("Burn rate en alertas de SLO significa…", ["Lo rápido que se gasta el error budget", "La temperatura de la CPU", "El coste por hora", "El número de despliegues"], "Alerta si se gasta demasiado rápido."),
        Q("Una fitness function típica en CI es…", ["Un test que falla si el dominio importa clases de infraestructura", "Un test de interfaz", "Un benchmark de la CPU del portátil", "Un linter de comentarios"], "Reglas de arquitectura automatizadas."),
    ],
)
