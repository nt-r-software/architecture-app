# Examen tipo carnet nº 5

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. Consistencia eventual significa…**

- A) Los datos nunca son consistentes
- B) Solo hay consistencia en eventos
- C) Todos verán el mismo dato, pero no necesariamente al instante
- D) Se pierde un dato de vez en cuando

**2. Los tres pilares de la observabilidad son…**

- A) Dev, pre y pro
- B) CPU, RAM y disco
- C) Métricas, logs y trazas
- D) Alertas, dashboards y emails

**3. Para «dar el pego» con la jerga, lo importante es…**

- A) Usar el máximo de siglas posible
- B) Hablar solo en inglés
- C) Usar cada término solo si sabes explicarlo con un ejemplo
- D) Evitar cualquier término técnico

**4. El patrón outbox resuelve…**

- A) Guardar un cambio y publicar su evento sin perder ninguno (dual write)
- B) El cacheo de consultas
- C) La autenticación entre servicios
- D) El versionado de APIs

**5. ¿Qué hace el sharding?**

- A) Comprime las tablas
- B) Borra datos antiguos
- C) Copia la BD entera en otro servidor
- D) Reparte los datos entre varios servidores según una clave

**6. ¿Cuándo encaja mejor gRPC?**

- A) Guardar ficheros
- B) APIs públicas para navegadores sin proxy
- C) Enviar emails
- D) Comunicación interna entre servicios, rápida y tipada

**7. «¿Y si hay 100 veces más tráfico?» te están pidiendo…**

- A) Que cambies de proveedor cloud
- B) Identificar cuellos de botella y cómo escalar
- C) Que digas que no es posible
- D) Que reduzcas los requisitos

**8. ¿Qué hace un circuit breaker?**

- A) Cifra el tráfico
- B) Corta la luz del servidor
- C) Reinicia la base de datos
- D) Deja de llamar temporalmente a un servicio que falla

**9. 10 millones de peticiones al día son aproximadamente…**

- A) 1 por segundo
- B) Unas 115 peticiones por segundo de media
- C) 1 millón por segundo
- D) 10 000 por segundo

**10. ¿Qué hace CQRS?**

- A) Comprime los mensajes
- B) Replica la base de datos
- C) Cifra las consultas
- D) Separa el modelo de escritura del de lectura

**11. Una arquitectura orientada a eventos da sobre todo…**

- A) Depuración más sencilla
- B) Menos componentes
- C) Consistencia fuerte inmediata
- D) Desacoplamiento entre productores y consumidores

**12. Un usuario cambia su nombre y al recargar ve el antiguo. Causa probable…**

- A) Lectura desde una réplica con retraso o caché sin invalidar
- B) El usuario no guardó
- C) La base de datos es NoSQL
- D) Falta un índice

**13. ¿Cuántos pilares tiene AWS Well-Architected?**

- A) 10
- B) 6
- C) 4
- D) 5

**14. La «S» de SOLID significa…**

- A) Servicios sin estado
- B) Seguridad ante todo
- C) Responsabilidad única: un solo motivo para cambiar
- D) Simplicidad

**15. ¿Para qué sirve una réplica de lectura?**

- A) Aceptar más escrituras
- B) Repartir las consultas de lectura y descargar la primaria
- C) Cifrar los datos
- D) Hacer de caché del navegador

**16. ¿Qué es arc42?**

- A) Un servicio de AWS
- B) Un lenguaje de programación
- C) Una plantilla de documentación de arquitectura con 12 secciones
- D) Un patrón de microservicios

**17. ¿Para qué sirve un channel manager?**

- A) Calcular las nóminas
- B) Cobrar con tarjeta
- C) Repartir ARI a las OTAs y recibir sus reservas
- D) Gestionar el check-in

**18. Principal inconveniente de serverless (Lambda)…**

- A) Pagas aunque no se use
- B) Arranques en frío, límites y dependencia del proveedor
- C) No escala
- D) Tienes que parchear el sistema operativo

**19. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 500
- B) 404
- C) 403
- D) 401

**20. Una fitness function es…**

- A) Un test automático que comprueba una característica de arquitectura
- B) Una función Lambda de gimnasio
- C) Una métrica de CPU
- D) Un indicador de rendimiento del equipo

**21. Un «bounded context» en DDD es…**

- A) Un límite donde un modelo y sus términos tienen un significado único
- B) El límite de memoria de un servicio
- C) Una subred privada
- D) Una transacción de base de datos

**22. La deuda técnica…**

- A) Es el dinero que se debe al proveedor
- B) Es el coste de las licencias
- C) Son bugs de seguridad únicamente
- D) Son atajos que habrá que pagar después con trabajo extra

**23. Según la ley de Conway…**

- A) Añadir gente a un proyecto retrasado lo retrasa más
- B) Los sistemas reflejan la estructura de comunicación de la organización
- C) Todo sistema tiende al desorden
- D) Cada 18 meses se duplica la potencia de cómputo

**24. ¿Cómo cierras un diseño en la entrevista?**

- A) Pides la siguiente pregunta
- B) Borras la pizarra
- C) Dices «y ya está»
- D) Resumes decisiones, trade-offs y qué mejorarías con más tiempo

**25. ¿Cuál NO es un pilar de Well-Architected?**

- A) Optimización de costes
- B) Fiabilidad
- C) Sostenibilidad
- D) Portabilidad

**26. ¿Para qué se añade jitter a los reintentos?**

- A) Para cifrar las peticiones
- B) Para que los clientes no reintenten todos a la vez
- C) Para ahorrar memoria
- D) Para que los reintentos sean más rápidos

**27. Ante «diseña una app como Uber», lo PRIMERO es…**

- A) Preguntar requisitos: usuarios, volumen, qué es crítico
- B) Decir que se hará en Kubernetes
- C) Elegir la base de datos
- D) Dibujar los microservicios

**28. ¿Qué sistema tiene el inventario y las reservas de TODA la cadena?**

- A) CRM
- B) CRS
- C) GDS
- D) PMS

**29. Un arquitecto empresarial se centra en…**

- A) Programar el frontend
- B) El conjunto de sistemas de toda la empresa y su alineación con la estrategia
- C) La configuración de un servidor concreto
- D) El código de una sola clase

**30. ¿Qué es SOA?**

- A) Un tipo de base de datos
- B) Arquitectura orientada a servicios, a menudo con un bus central (ESB)
- C) Un protocolo de red
- D) Un servicio de AWS

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **C**. Aceptable para likes; no para saldos.
2. **C**. OpenTelemetry cubre los tres.
3. **C**. La jerga sin fondo se detecta en la segunda pregunta.
4. **A**. Evento y cambio en la misma transacción; otro proceso publica.
5. **D**. Escala escrituras horizontalmente.
6. **D**. Protobuf + HTTP/2: rápido y con contrato fuerte.
7. **B**. Caché, réplicas, sharding, colas, CDN… con sus trade-offs.
8. **D**. Evita fallos en cascada y da un fallback.
9. **B**. Un día ≈ 86 400 s. Y para el pico, multiplica.
10. **D**. Command Query Responsibility Segregation.
11. **D**. A cambio, más difícil de seguir: hace falta buena observabilidad.
12. **A**. Read-your-writes: tras escribir, lee de la primaria.
13. **B**. Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, costes y sostenibilidad.
14. **C**. Single Responsibility Principle.
15. **B**. Ojo con el retraso de replicación.
16. **C**. Contexto, restricciones, estrategia, vistas, decisiones, riesgos, glosario…
17. **C**. Una sola integración en vez de una por OTA.
18. **B**. A cambio: cero servidores que gestionar y pago por uso.
19. **C**. 401 = no autenticado; 403 = autenticado sin permiso.
20. **A**. Ej.: ArchUnit falla si el dominio importa la BD.
21. **A**. «Producto» significa cosas distintas en Catálogo y en Almacén.
22. **D**. Se registra, se prioriza y se paga poco a poco.
23. **B**. Tres equipos tienden a producir tres componentes. Por eso arquitectura y organización van juntas.
24. **D**. Demuestra que priorizas y conoces los límites de tu diseño.
25. **D**. La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.
26. **B**. Evita la estampida (thundering herd).
27. **A**. Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.
28. **B**. El PMS es de cada hotel; el CRS es central.
29. **B**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
30. **B**. Precursora de los microservicios, con servicios más grandes y bus central.

</details>
