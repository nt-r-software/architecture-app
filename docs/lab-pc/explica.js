/* Explica en español sencillo cada línea de los bloques de código del curso de arquitectura:
   Mermaid (flowchart, secuencia, C4, ER), ADR en Markdown, OpenAPI, SQL, HTTP, Java/TypeScript y cálculos.
   explicaComando(linea, bloque) -> texto corto ('' si no hace falta explicar nada).
   Se llama igual que en el lab de DevOps para que Lumi (profe.js) funcione sin cambios. */
const explicaComando = (() => {
  const R = [
    // ---------- Mermaid ----------
    [/^flowchart (LR|TD|TB|RL)/, m => `Empieza un diagrama de flujo en Mermaid; ${m[1] === 'LR' ? 'de izquierda a derecha' : 'de arriba abajo'}.`],
    [/^graph (LR|TD|TB)/, 'Empieza un diagrama de cajas y flechas en Mermaid.'],
    [/^sequenceDiagram/, 'Empieza un diagrama de secuencia: el tiempo va hacia abajo.'],
    [/^erDiagram/, 'Empieza un diagrama entidad-relación (modelo de datos).'],
    [/^classDiagram/, 'Empieza un diagrama de clases UML.'],
    [/^C4Context/, 'Empieza un diagrama C4 de contexto (nivel 1): el sistema y lo que lo rodea.'],
    [/^C4Container/, 'Empieza un diagrama C4 de contenedores (nivel 2): las piezas desplegables.'],
    [/^C4Component/, 'Empieza un diagrama C4 de componentes (nivel 3): lo de dentro de un contenedor.'],
    [/^Person(_Ext)?\((\w+), *"([^"]+)"/, m => `Una persona que usa el sistema: «${m[3]}».`],
    [/^System_Ext\((\w+), *"([^"]+)"/, m => `Un sistema externo (no es tuyo): «${m[2]}».`],
    [/^System\((\w+), *"([^"]+)"/, m => `Tu sistema, como una sola caja: «${m[2]}».`],
    [/^System_Boundary\((\w+), *"([^"]+)"/, m => `El límite (boundary) de «${m[2]}»: lo de dentro es tuyo.`],
    [/^ContainerDb\((\w+), *"([^"]+)", *"([^"]+)"/, m => `Una base de datos «${m[2]}» hecha con ${m[3]}.`],
    [/^ContainerQueue\((\w+), *"([^"]+)", *"([^"]+)"/, m => `Una cola de mensajes «${m[2]}» (${m[3]}).`],
    [/^Container\((\w+), *"([^"]+)", *"([^"]+)"/, m => `Un contenedor C4 (algo desplegable) «${m[2]}» hecho con ${m[3]}.`],
    [/^Rel\((\w+), *(\w+), *"([^"]+)"(?:, *"([^"]+)")?/, m => `Flecha de ${m[1]} a ${m[2]}: «${m[3]}»${m[4] ? ' por ' + m[4] : ''}.`],
    [/^participant (\w+)(?: as (.+))?/, m => `Un participante (una columna con su línea de vida): ${m[2] || m[1]}.`],
    [/^actor (\w+)(?: as (.+))?/, m => `Una persona que participa: ${m[2] || m[1]}.`],
    [/^(\w+)--x(\w+): *(.+)/, m => `Algo falla entre ${m[2]} y ${m[1]}: ${m[3]}.`],
    [/^(\w+)-->>(\w+): *(.+)/, m => `Respuesta de ${m[1]} a ${m[2]} (línea discontinua): ${m[3]}.`],
    [/^(\w+)->>(\w+): *(.+)/, m => `${m[1]} llama a ${m[2]}: ${m[3]}.`],
    [/^(\w+)-\)(\w+): *(.+)/, m => `${m[1]} envía un mensaje asíncrono a ${m[2]} (no espera): ${m[3]}.`],
    [/^Note over (.+?): *(.+)/, m => `Nota sobre ${m[1]}: ${m[2]}.`],
    [/^alt (.+)/, m => `Bloque alternativo: si ${m[1]}…`],
    [/^else (.+)/, m => `…y si no: ${m[1]}.`],
    [/^loop (.+)/, m => `Se repite: ${m[1]}.`],
    [/^(\w+) \|\|--o\{ (\w+) *: *(.+)/, m => `Relación 1 a N: un ${m[1]} tiene muchos ${m[2]} (${m[3]}).`],
    [/^(\w+) \}o--o\{ (\w+)/, m => `Relación N a M entre ${m[1]} y ${m[2]}.`],
    [/^(\w+)(\[|\(\[|\[\(|\{|\(\()"?([^"\]\)\}]+)"?(\]|\]\)|\)\]|\}|\)\)) *(-->|-.->|==>)/, m => `Caja «${m[3]}» que conecta con la siguiente.`],
    [/^(\w+) *(-->|-.->|==>) *\|([^|]+)\| *(\w+)/, m => `Flecha de ${m[1]} a ${m[4]} con la etiqueta «${m[3]}»${m[2] === '-.->' ? ' (discontinua: asíncrona)' : ''}.`],
    [/^(\w+) *-\.-> *(\w+)/, m => `Flecha discontinua de ${m[1]} a ${m[2]}: suele significar asíncrono.`],
    [/^(\w+) *--> *(\w+)/, m => `Flecha de ${m[1]} a ${m[2]}.`],
    [/^subgraph (.+)/, m => `Agrupa cajas dentro de un recuadro: «${m[1].replace(/["\[\]]/g, '')}».`],
    [/^end$/, 'Cierra el bloque o el recuadro.'],
    // ---------- ADR / Markdown ----------
    [/^# ADR-?(\d+):? *(.+)/, m => `Título del ADR número ${m[1]}: la decisión en una frase.`],
    [/^## Contexto/, 'Contexto: los hechos y requisitos que obligan a decidir.'],
    [/^## Decisi[oó]n/, 'La decisión, en una o dos frases claras.'],
    [/^## (Alternativas|Opciones)/, 'Lo que se descartó y por qué: lo más valioso dentro de un año.'],
    [/^## Consecuencias/, 'Lo bueno y lo malo que aceptas: el trade-off por escrito.'],
    [/^Estado: *(\w+)/, m => `Estado del ADR: ${m[1]} (propuesto, aceptado, rechazado o sustituido).`],
    // ---------- OpenAPI / YAML ----------
    [/^openapi: *([\d.]+)/, m => `Documento OpenAPI versión ${m[1]}: el contrato de la API.`],
    [/^info:/, 'Datos de la API: nombre y versión.'],
    [/^paths:/, 'Aquí empiezan las rutas (endpoints) de la API.'],
    [/^\/([\w{}\/-]*):$/, m => `La ruta /${m[1]}: un recurso de la API.`],
    [/^(get|post|put|patch|delete):/, m => ({get: 'GET: leer el recurso.', post: 'POST: crear algo nuevo (no idempotente).', put: 'PUT: reemplazar el recurso entero (idempotente).', patch: 'PATCH: cambiar solo algunos campos.', delete: 'DELETE: borrar el recurso.'})[m[1]]],
    [/^responses:/, 'Las respuestas posibles, por código HTTP.'],
    [/^'?20([01])'?:/, m => m[1] === '1' ? '201 Created: se creó el recurso.' : '200 OK: todo bien.'],
    [/^'?400'?:/, '400: la petición tiene datos no válidos (culpa del cliente).'],
    [/^'?401'?:/, '401: no sé quién eres (falta autenticación).'],
    [/^'?403'?:/, '403: sé quién eres pero no tienes permiso.'],
    [/^'?404'?:/, '404: no existe.'],
    [/^'?409'?:/, '409: conflicto con el estado actual (por ejemplo, clave repetida).'],
    [/^'?429'?:/, '429: demasiadas peticiones (rate limiting).'],
    [/Idempotency-Key/, 'Clave de idempotencia: si se reintenta con la misma clave, no se hace dos veces.'],
    [/^requestBody/, 'El cuerpo que manda el cliente, con su esquema.'],
    [/^components:/, 'Piezas reutilizables del contrato: esquemas, parámetros, seguridad.'],
    // ---------- HTTP ----------
    [/^(GET|POST|PUT|PATCH|DELETE) (\/\S*)/, m => `Petición ${m[1]} a ${m[2]}.`],
    [/^HTTP\/[\d.]+ (\d{3})/, m => `El servidor responde con el código ${m[1]}.`],
    [/^Authorization: Bearer/, 'Cabecera con el token (por ejemplo un JWT) que dice quién llama.'],
    [/^Retry-After/, 'Cuánto esperar antes de reintentar.'],
    [/^curl /, 'Hace una petición HTTP desde la terminal.'],
    // ---------- SQL ----------
    [/^CREATE TABLE (\w+)/i, m => `Crea la tabla «${m[1]}».`],
    [/^CREATE (UNIQUE )?INDEX (\w+) ON (\w+)\s*\(([^)]+)\)/i, m => `Crea un índice${m[1] ? ' único' : ''} sobre ${m[4]} de la tabla ${m[3]}: búsquedas mucho más rápidas.`],
    [/^SELECT .* FROM (\w+)/i, m => `Lee datos de la tabla «${m[1]}».`],
    [/^INSERT INTO (\w+)/i, m => `Inserta una fila en «${m[1]}».`],
    [/^UPDATE (\w+)/i, m => `Modifica filas de «${m[1]}».`],
    [/^BEGIN|^START TRANSACTION/i, 'Empieza una transacción: lo que sigue se hace todo o nada.'],
    [/^COMMIT/i, 'Confirma la transacción: los cambios quedan guardados de golpe.'],
    [/^ROLLBACK/i, 'Deshace la transacción entera.'],
    [/^EXPLAIN/i, 'Pide a la base de datos su plan: así ves si usa índices o recorre toda la tabla.'],
    [/REFERENCES (\w+)/i, m => `Clave foránea: apunta a la tabla «${m[1]}».`],
    [/PRIMARY KEY/i, 'Clave primaria: identifica cada fila de forma única.'],
    [/FOR UPDATE/i, 'Bloquea las filas leídas hasta acabar la transacción (evita que otro las cambie a la vez).'],
    // ---------- Java / TypeScript ----------
    [/^(public )?interface (\w+)/, m => `Interfaz «${m[2]}»: en hexagonal, un puerto. Dice QUÉ se necesita, no CÓMO.`],
    [/^(public )?(final )?class (\w+) implements (\w+)/, m => `«${m[3]}» implementa «${m[4]}»: es un adaptador concreto.`],
    [/^(public )?record (\w+)/, m => `«${m[2]}» es un record inmutable: buen candidato a value object.`],
    [/^(public )?class (\w+)/, m => `Define la clase «${m[2]}».`],
    [/^@(\w+)/, m => `Anotación @${m[1]}: le dice al framework cómo tratar lo que sigue.`],
    [/^import .*(spring|jakarta|javax)/, 'Importa un framework. En el dominio, esto es una mala señal (acoplamiento).'],
    [/throw new (\w+)/, m => `Lanza el error ${m[1]} si se incumple una regla.`],
    // ---------- cálculos y notas ----------
    [/^(\d[\d.,]*\s*[MK]?)\s*.*(≈|=)\s*(.+)/, m => `Cálculo de servilleta: ${m[3]}.`],
    [/^REQUISITOS/, 'Primero se escriben los requisitos, con números.'],
    [/^N[UÚ]MEROS/, 'Estimaciones de capacidad en voz alta.'],
    [/^TRADE-OFFS?/, 'Qué ganas y qué pierdes con cada opción.'],
  ];
  return (linea, bloque) => {
    const l = String(linea || '').trim();
    if (!l || /^[#\-|+=_*`]+$/.test(l) || /^\/\//.test(l)) return '';
    for (const [re, f] of R) {const m = l.match(re); if (m) return typeof f === 'function' ? f(m) : f}
    return '';
  };
})();
