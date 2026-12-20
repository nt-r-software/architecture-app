# Tema 10. Entrevista de diseño de sistemas
T = dict(
    lecciones=[
        L(0, "Qué evalúan", "Cómo piensas, no la respuesta perfecta: si aclaras requisitos, si estimas, si diseñas simple primero, si ves los fallos y si explicas tus trade-offs. Y si comunicas con claridad."),
        L(0, "El método en 7 pasos", "Requisitos → estimaciones → API y datos → diseño de alto nivel → profundizar → cuellos de botella y fallos → resumen con trade-offs. Escríbelo en una esquina de la pizarra."),
        L(0, "Preguntas para empezar", "¿Quién lo usa y cuántos? ¿Qué funcionalidades entran? ¿Más lecturas o escrituras? ¿Qué latencia y disponibilidad? ¿Consistencia fuerte o eventual? ¿Global o un país?"),
        L(1, "Plantilla de alto nivel", "Casi todos los diseños empiezan igual; luego se adapta.",
          code="flowchart LR\n  C[Cliente] --> CDN\n  CDN --> LB[Balanceador]\n  LB --> API[API x N stateless]\n  API --> Cache[(Redis)]\n  API --> DB[(BD primaria + réplicas)]\n  API -.-> Q[Cola] -.-> W[Workers]\n  W --> S3[(Almacenamiento)]"),
        L(1, "Acortador de URLs", "Lecturas 100:1. IDs en base62 desde un contador o rangos preasignados (sin colisiones). Clave-valor para la tabla. Caché de las URLs populares. 301 (cacheable) vs 302 (más analítica)."),
        L(1, "Sistema de reservas", "El clásico para travel tech: búsqueda (caché, consistencia eventual) separada de reserva (consistencia fuerte en el inventario). Bloqueo temporal de la habitación con caducidad mientras paga; saga con compensación si el pago falla; idempotencia en todo."),
        L(2, "Feed / timeline", "Fan-out en escritura (precalcular el timeline de cada seguidor, rápido de leer) vs fan-out en lectura (calcular al pedir). Híbrido para cuentas con millones de seguidores."),
        L(2, "Chat y notificaciones", "WebSockets para tiempo real, cola para entregar a dispositivos desconectados (push), almacenamiento por conversación ordenado por tiempo, estado de «leído» con consistencia eventual."),
        L(2, "Historias STAR con números", "Situación, Tarea, Acción, Resultado. El resultado con número: «el coste bajó un 30 %», «de 2 h a 10 min por despliegue», «cero caídas en la campaña». Prepara 5: logro técnico, fallo, conflicto, liderazgo y decisión difícil."),
        L(3, "Liderar la conversación", "Narra lo que haces, pregunta «¿quieres que profundice en X o en Y?», vigila el tiempo, y si el entrevistador te lleva a un sitio, síguele: te está dando pistas."),
        L(3, "Preguntas de arquitecto senior", "«¿Cómo decides entre construir o comprar?», «¿Cómo influyes en equipos que no dependen de ti?», «¿Cómo gestionas la deuda técnica con negocio?». Responde con un marco y un ejemplo real."),
    ],
    labs=[
        LAB("t10-simulacro", "Simulacro de 45 minutos", "Diseñar un sistema de reservas de hotel con cronómetro.", 45, [
            P("5 min: escribe requisitos funcionales y no funcionales con números."),
            P("5 min: estimaciones (búsquedas/s, reservas/s, almacenamiento)."),
            P("5 min: API (GET /disponibilidad, POST /reservas) y modelo de datos."),
            P("10 min: diagrama de alto nivel con caché, inventario, cola y pagos."),
            P("15 min: profundiza en evitar el overbooking y en aguantar el pico de una campaña."),
            P("5 min: resume decisiones y trade-offs en voz alta (grábate).", ok="Has hecho un diseño completo en tiempo."),
        ]),
        LAB("t10-star", "Tus 5 historias", "Preparar historias de experiencia con resultados medibles.", 40, [
            P("Historia técnica: tu lab de Terraform (IaC, multi-AZ, OIDC, presupuestos)."),
            P("Historia de fallo: algo que salió mal y qué cambiaste."),
            P("Historia de conflicto técnico y cómo se resolvió (datos, ADR)."),
            P("Historia de mejora de coste o rendimiento con número."),
            P("Ensaya cada una en 2 minutos en voz alta.", ok="Las cuentas sin leer y con un número al final."),
        ]),
    ],
    retos=[
        R("Método para contar experiencias: Situación, Tarea, Acción, Resultado (siglas):", [r"star"], "STAR"),
        R("Un día tiene aproximadamente cuántos segundos? (redondea a miles)", [r"86[ .,]?4|86[ .,]?400|^86 ?000|^86k|^90[ .,]?000|^100[ .,]?000"], "86 400"),
        R("En un acortador de URLs, ¿qué codificación de 62 caracteres se usa para el código?", [r"base ?62"], "base62"),
        R("Precalcular el timeline de cada seguidor al publicar: fan-out en…", [r"escritura", r"write"], "escritura"),
    ],
    averias=[
        A("Empiezas la entrevista y te dicen: «diseña Booking.com».", ["Preguntar alcance y números, y acotar (buscar, reservar, pagar)", "Dibujar 20 microservicios", "Hablar de Kubernetes", "Pedir otra pregunta"], 0,
          "Siempre requisitos primero, y acotar."),
        A("A mitad del diseño te das cuenta de que te equivocaste en una decisión.", ["Decirlo, explicar por qué y corregir", "Seguir como si nada", "Borrar todo y empezar de cero", "Cambiar de tema"], 0,
          "Corregirte con criterio puntúa: demuestra pensamiento crítico."),
        A("Te preguntan por una tecnología que no conoces (por ejemplo, Cassandra).", ["Decir que no la has usado y razonar desde principios (NoSQL de columnas, escrituras masivas)", "Inventar que la usaste", "Quedarte callada", "Decir que es mala"], 0,
          "Honestidad + razonamiento."),
    ],
    preguntas=[
        Q("En un sistema de reservas, ¿qué parte exige consistencia fuerte?", ["El descuento de inventario al reservar", "Los resultados de búsqueda", "Las fotos del hotel", "Las reseñas"], "Búsqueda puede ser eventual; la reserva no."),
        Q("Fan-out en escritura es malo para…", ["Cuentas con millones de seguidores", "Usuarios con pocos seguidores", "Lecturas rápidas", "Sistemas pequeños"], "Por eso se usa un híbrido."),
        Q("Al cerrar tu diseño conviene…", ["Resumir decisiones, trade-offs y mejoras con más tiempo", "Preguntar el salario", "Decir que es perfecto", "Borrar la pizarra"], "Demuestra que conoces los límites."),
    ],
)
