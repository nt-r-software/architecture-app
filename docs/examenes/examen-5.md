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

**3. El patrón outbox resuelve…**

- A) La autenticación entre servicios
- B) El cacheo de consultas
- C) Guardar un cambio y publicar su evento sin perder ninguno (dual write)
- D) El versionado de APIs

**4. ¿Qué hace el sharding?**

- A) Reparte los datos entre varios servidores según una clave
- B) Comprime las tablas
- C) Copia la BD entera en otro servidor
- D) Borra datos antiguos

**5. ¿Cuándo encaja mejor gRPC?**

- A) Enviar emails
- B) Guardar ficheros
- C) APIs públicas para navegadores sin proxy
- D) Comunicación interna entre servicios, rápida y tipada

**6. ¿Qué hace un circuit breaker?**

- A) Reinicia la base de datos
- B) Corta la luz del servidor
- C) Cifra el tráfico
- D) Deja de llamar temporalmente a un servicio que falla

**7. 10 millones de peticiones al día son aproximadamente…**

- A) 1 por segundo
- B) Unas 115 peticiones por segundo de media
- C) 1 millón por segundo
- D) 10 000 por segundo

**8. ¿Qué hace CQRS?**

- A) Replica la base de datos
- B) Cifra las consultas
- C) Comprime los mensajes
- D) Separa el modelo de escritura del de lectura

**9. Una arquitectura orientada a eventos da sobre todo…**

- A) Depuración más sencilla
- B) Desacoplamiento entre productores y consumidores
- C) Menos componentes
- D) Consistencia fuerte inmediata

**10. Un usuario cambia su nombre y al recargar ve el antiguo. Causa probable…**

- A) Falta un índice
- B) La base de datos es NoSQL
- C) El usuario no guardó
- D) Lectura desde una réplica con retraso o caché sin invalidar

**11. ¿Cuántos pilares tiene AWS Well-Architected?**

- A) 5
- B) 10
- C) 4
- D) 6

**12. La «S» de SOLID significa…**

- A) Responsabilidad única: un solo motivo para cambiar
- B) Seguridad ante todo
- C) Servicios sin estado
- D) Simplicidad

**13. ¿Para qué sirve una réplica de lectura?**

- A) Hacer de caché del navegador
- B) Repartir las consultas de lectura y descargar la primaria
- C) Aceptar más escrituras
- D) Cifrar los datos

**14. ¿Qué es arc42?**

- A) Un servicio de AWS
- B) Un lenguaje de programación
- C) Una plantilla de documentación de arquitectura con 12 secciones
- D) Un patrón de microservicios

**15. ¿Qué significa STAR en las preguntas de experiencia?**

- A) Sistema, Tiempo, Arquitectura, Riesgo
- B) Situación, Tarea, Acción, Resultado
- C) Seguridad, Test, API, Red
- D) Start, Test, Apply, Review

**16. Principal inconveniente de serverless (Lambda)…**

- A) Pagas aunque no se use
- B) Tienes que parchear el sistema operativo
- C) Arranques en frío, límites y dependencia del proveedor
- D) No escala

**17. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 500
- B) 404
- C) 403
- D) 401

**18. Un «bounded context» en DDD es…**

- A) Una transacción de base de datos
- B) Un límite donde un modelo y sus términos tienen un significado único
- C) Una subred privada
- D) El límite de memoria de un servicio

**19. Según la ley de Conway…**

- A) Todo sistema tiende al desorden
- B) Añadir gente a un proyecto retrasado lo retrasa más
- C) Los sistemas reflejan la estructura de comunicación de la organización
- D) Cada 18 meses se duplica la potencia de cómputo

**20. SLO vs SLA…**

- A) SLO es el objetivo interno; SLA el acuerdo con el cliente con penalización
- B) Son lo mismo
- C) SLO mide coste y SLA latencia
- D) SLA es interno y SLO externo

**21. ¿Cuál NO es un pilar de Well-Architected?**

- A) Portabilidad
- B) Fiabilidad
- C) Optimización de costes
- D) Sostenibilidad

**22. ¿Para qué se añade jitter a los reintentos?**

- A) Para que los reintentos sean más rápidos
- B) Para ahorrar memoria
- C) Para cifrar las peticiones
- D) Para que los clientes no reintenten todos a la vez

**23. Ante «diseña una app como Uber», lo PRIMERO es…**

- A) Elegir la base de datos
- B) Preguntar requisitos: usuarios, volumen, qué es crítico
- C) Decir que se hará en Kubernetes
- D) Dibujar los microservicios

**24. Primer paso en una entrevista de diseño de sistemas…**

- A) Elegir la base de datos
- B) Escribir código
- C) Dibujar los microservicios
- D) Aclarar requisitos funcionales y no funcionales

**25. Un arquitecto empresarial se centra en…**

- A) Programar el frontend
- B) El código de una sola clase
- C) La configuración de un servidor concreto
- D) El conjunto de sistemas de toda la empresa y su alineación con la estrategia

**26. ¿Qué es SOA?**

- A) Un protocolo de red
- B) Arquitectura orientada a servicios, a menudo con un bus central (ESB)
- C) Un servicio de AWS
- D) Un tipo de base de datos

**27. Una fitness function es…**

- A) Un test automático que comprueba una característica de arquitectura
- B) Una métrica de CPU
- C) Un indicador de rendimiento del equipo
- D) Una función Lambda de gimnasio

**28. Para explicar el orden de llamadas de un login con SSO, usas…**

- A) Un diagrama de despliegue
- B) Un diagrama de secuencia
- C) Un diagrama ER
- D) Un diagrama de contexto

**29. Proponen DDD + CQRS + event sourcing para un CRUD de 3 tablas. Es…**

- A) Lo mínimo recomendable
- B) Sobreingeniería: la complejidad no se corresponde con el problema
- C) Obligatorio en la nube
- D) La única forma correcta

**30. ¿Qué es una capa anticorrupción (ACL)?**

- A) Una lista de control de acceso de red
- B) Un traductor que protege tu modelo del modelo de otro sistema
- C) Un antivirus
- D) Un firewall de aplicaciones

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **C**. Aceptable para likes; no para saldos.
2. **C**. OpenTelemetry cubre los tres.
3. **C**. Evento y cambio en la misma transacción; otro proceso publica.
4. **A**. Escala escrituras horizontalmente.
5. **D**. Protobuf + HTTP/2: rápido y con contrato fuerte.
6. **D**. Evita fallos en cascada y da un fallback.
7. **B**. Un día ≈ 86 400 s. Y para el pico, multiplica.
8. **D**. Command Query Responsibility Segregation.
9. **B**. A cambio, más difícil de seguir: hace falta buena observabilidad.
10. **D**. Read-your-writes: tras escribir, lee de la primaria.
11. **D**. Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, costes y sostenibilidad.
12. **A**. Single Responsibility Principle.
13. **B**. Ojo con el retraso de replicación.
14. **C**. Contexto, restricciones, estrategia, vistas, decisiones, riesgos, glosario…
15. **B**. Con números en el resultado.
16. **C**. A cambio: cero servidores que gestionar y pago por uso.
17. **C**. 401 = no autenticado; 403 = autenticado sin permiso.
18. **B**. «Producto» significa cosas distintas en Catálogo y en Almacén.
19. **C**. Tres equipos tienden a producir tres componentes. Por eso arquitectura y organización van juntas.
20. **A**. El SLO suele ser más exigente que el SLA.
21. **A**. La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.
22. **D**. Evita la estampida (thundering herd).
23. **B**. Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.
24. **D**. Y acotar el alcance.
25. **D**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
26. **B**. Precursora de los microservicios, con servicios más grandes y bus central.
27. **A**. Ej.: ArchUnit falla si el dominio importa la BD.
28. **B**. Lo que pasa en el tiempo se cuenta con secuencia.
29. **B**. Complejidad accidental. KISS y YAGNI.
30. **B**. Típica al integrarse con legados.

</details>
