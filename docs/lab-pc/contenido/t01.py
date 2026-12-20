# Tema 1. Qué hace un arquitecto de software
T = dict(
    lecciones=[
        L(0, "Arquitectura = decisiones caras de cambiar", "La arquitectura no son los dibujos: son las decisiones que costará mucho cambiar después. Cómo se parte el sistema, cómo se comunican las piezas, dónde viven los datos, en qué nube corre."),
        L(0, "Tipos de arquitecto", "Arquitecto de software (un sistema por dentro), de soluciones (resolver un problema de negocio combinando sistemas), cloud (red, cuentas, seguridad, coste en la nube) y empresarial (el mapa de toda la empresa). Un tech lead hace mucho de arquitecto de software en su equipo."),
        L(0, "Funcional vs no funcional", "Funcional: lo que hace («el cliente reserva una habitación»). No funcional: cómo de bien («el 99 % de búsquedas en menos de 500 ms, 99,9 % disponible, cumpliendo RGPD»). La arquitectura la deciden sobre todo los no funcionales."),
        L(1, "Los atributos de calidad típicos", "Disponibilidad, rendimiento, escalabilidad, seguridad, mantenibilidad, coste, observabilidad, portabilidad, usabilidad. No se pueden maximizar todos: priorízalos con negocio. Si todo es prioritario, nada lo es.",
          ojo="Pide siempre un número: «rápido» no es un requisito, «p99 < 300 ms» sí."),
        L(1, "Escenarios de calidad", "Una forma concreta de escribir un no funcional: estímulo, entorno y respuesta medible. «Con 2 000 usuarios a la vez en Black Friday, una búsqueda responde en menos de 1 s en el 95 % de los casos».",
          code="Estímulo:  2 000 búsquedas concurrentes\nEntorno:   pico de campaña, 1 AZ caída\nRespuesta: p95 < 1 s, 0 errores 5xx"),
        L(1, "El ADR", "Architecture Decision Record: un archivo corto por decisión con contexto, decisión, alternativas y consecuencias. Se guarda en el repo (docs/adr) y no se borra: si cambia, se escribe otro que lo sustituye.",
          code="# ADR-0004: Mensajería con SQS\nEstado: Aceptado\n## Contexto\n## Decisión\n## Alternativas\n## Consecuencias"),
        L(2, "Trade-off analysis", "Para decidir, tabla de opciones contra los atributos de calidad que importan, con peso. No es matemática exacta: es una forma de hacer explícita la conversación y dejarla por escrito.",
          ojo="Nombra siempre al menos dos alternativas antes de elegir. Es lo que más se nota en una entrevista."),
        L(2, "Hablar con cada público", "Negocio quiere coste, riesgo y plazo. Producto quiere qué se puede hacer y cuándo. Desarrollo quiere contratos, límites y ejemplos. Operaciones quiere cómo se despliega, se vigila y se recupera. El mismo diseño, cuatro conversaciones."),
        L(2, "Puertas de una y dos direcciones", "Lo irreversible (proveedor cloud, modelo de datos central) merece análisis y ADR. Lo reversible (una librería de logs) se decide rápido. Distinguirlas evita parálisis."),
        L(3, "Ley de Conway y Team Topologies", "El sistema copia la comunicación de la organización. Por eso el arquitecto también opina de equipos: equipos alineados a flujo de negocio, equipos de plataforma, equipos habilitadores. Maniobra inversa de Conway: organiza equipos según la arquitectura que quieres."),
        L(3, "Gobernanza sin burocracia", "Principios cortos, ADRs, revisiones de diseño (RFC) abiertas, plantillas (golden paths) y fitness functions en CI. Guardarraíles en lugar de aprobaciones: los equipos van rápido dentro de límites seguros."),
    ],
    labs=[
        LAB("t1-requisitos", "De idea vaga a requisitos medibles", "Convertir «queremos una app de reservas» en requisitos que permitan diseñar.", 30, [
            P("Elige un producto real: la web de reservas de una cadena hotelera."),
            P("Escribe 6 requisitos funcionales en una línea cada uno (buscar, reservar, cancelar, pagar, fidelización, área de cliente)."),
            P("Escribe 5 no funcionales con número usando escenarios de calidad.", "Estímulo:  ...\nEntorno:   ...\nRespuesta: ..."),
            P("Ordena los no funcionales por prioridad y justifica el primero en una frase.", ok="Tienes una lista priorizada y medible."),
        ]),
        LAB("t1-adr", "Tu primer ADR", "Documentar una decisión real de tu lab de Terraform.", 20, [
            P("Crea docs/adr/0001-terraform.md en tu repo."),
            P("Rellena la plantilla.", "# ADR-0001: Infraestructura con Terraform\nEstado: Aceptado\n## Contexto\nEntornos creados a mano, imposibles de reproducir.\n## Decisión\nToda la infraestructura en Terraform con estado remoto en S3.\n## Alternativas\n- CloudFormation: solo AWS\n- Consola a mano: no reproducible\n## Consecuencias\n+ Entornos reproducibles y revisados en PR\n- Curva de aprendizaje de HCL"),
            P("Añade un segundo ADR con una decisión de coste (por ejemplo, no usar NAT Gateway en el lab).", ok="Tienes dos decisiones con su porqué, listas para contarlas en una entrevista."),
        ]),
    ],
    retos=[
        R("¿Cómo se llama el documento corto que registra una decisión de arquitectura con su contexto y consecuencias? (siglas)", [r"\badr\b", r"architecture decision record"], "ADR", "Tres letras: Architecture Decision Record."),
        R("Ganar algo a cambio de perder otra cosa. ¿Cómo lo llama un arquitecto? (en inglés)", [r"trade.?off"], "trade-off"),
        R("Ley que dice que los sistemas copian la estructura de comunicación de la organización: ley de…", [r"conway"], "Conway"),
        R("¿Qué tipo de requisito es «el 99 % de las búsquedas responde en menos de 300 ms»? (funcional / no funcional)", [r"^no funcional", r"non.?functional", r"atributo de calidad"], "no funcional"),
    ],
    averias=[
        A("Negocio te pide «una app rápida y que no se caiga nunca» para dentro de un mes.", ["Traducirlo a números (latencia, disponibilidad) y negociar coste y plazo", "Empezar a programar ya", "Elegir microservicios para que escale", "Decir que es imposible"], 0,
          "Los no funcionales se cuantifican y se negocian: cada 9 de disponibilidad cuesta mucho más."),
        A("Dos seniors llevan una semana discutiendo si usar Kafka o RabbitMQ.", ["Volver a los requisitos, comparar en una tabla y cerrar con un ADR", "Votar a mano alzada", "Usar los dos", "Esperar a que uno se canse"], 0,
          "Discusiones técnicas se cierran con requisitos, trade-offs y una decisión escrita."),
        A("Llegas a un equipo nuevo y nadie sabe por qué el sistema es como es.", ["Recuperar decisiones con entrevistas y empezar a escribir ADRs", "Reescribirlo todo", "Ignorarlo y seguir", "Pedir otro equipo"], 0,
          "El primer paso es entender y documentar; cambiar sin entender suele salir caro."),
    ],
    preguntas=[
        Q("¿Qué decide más la arquitectura de un sistema?", ["Los requisitos no funcionales (atributos de calidad)", "El color de la interfaz", "El número de pantallas", "El lenguaje favorito del equipo"], "Disponibilidad, rendimiento, seguridad, coste… mueven la arquitectura."),
        Q("Un escenario de calidad tiene…", ["Estímulo, entorno y respuesta medible", "Título, autor y fecha", "Clases, métodos y atributos", "Usuario, contraseña y rol"], "Así un no funcional se puede comprobar."),
        Q("Gobernanza ligera significa…", ["Guardarraíles (principios, plantillas, checks automáticos) en vez de aprobaciones para todo", "No tener ninguna regla", "Que el arquitecto apruebe cada PR", "Un comité mensual obligatorio"], "Los equipos van rápido dentro de límites seguros."),
    ],
)
