# Examen tipo carnet nº 1

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. ¿Qué es arc42?**

- A) Un servicio de AWS
- B) Un patrón de microservicios
- C) Un lenguaje de programación
- D) Una plantilla de documentación de arquitectura con 12 secciones

**2. ¿Qué es una saga?**

- A) Un log de errores
- B) Un framework de frontend
- C) Un tipo de base de datos
- D) Una transacción larga en pasos locales con compensaciones

**3. La «D» de SOLID (inversión de dependencias) dice…**

- A) Documentar cada clase
- B) Depender de abstracciones, no de implementaciones concretas
- C) Desplegar a diario
- D) Duplicar código cuando haga falta

**4. Autenticación vs autorización…**

- A) Contraseña vs usuario
- B) Quién eres vs qué puedes hacer
- C) Qué puedes hacer vs quién eres
- D) Son lo mismo

**5. Principal inconveniente de serverless (Lambda)…**

- A) No escala
- B) Tienes que parchear el sistema operativo
- C) Pagas aunque no se use
- D) Arranques en frío, límites y dependencia del proveedor

**6. Encuentran una clave de AWS en GitHub. Lo primero…**

- A) Hacer el repo privado
- B) Esperar a ver si alguien la usa
- C) Borrar el commit y olvidarlo
- D) Revocarla y rotarla inmediatamente

**7. ¿Qué es FinOps?**

- A) Gestionar y optimizar el coste de la nube entre técnicos y finanzas
- B) Un lenguaje de programación financiero
- C) Un servicio de contabilidad de AWS
- D) Un tipo de base de datos

**8. ¿Para qué sirve una traza distribuida?**

- A) Seguir una petición a través de todos los servicios
- B) Contar usuarios
- C) Hacer backups
- D) Cifrar el tráfico

**9. Te cambian un requisito a mitad del live. Lo correcto es…**

- A) Repetirlo, decir qué piezas cambian y qué cuesta
- B) Ignorarlo
- C) Rehacer todo en silencio
- D) Quejarte

**10. 99,9 % de disponibilidad anual equivale aproximadamente a…**

- A) 52 minutos al año
- B) 8,7 horas de caída al año
- C) 5 minutos al año
- D) 3,6 días al año

**11. «¿Y si hay 100 veces más tráfico?» te están pidiendo…**

- A) Que cambies de proveedor cloud
- B) Identificar cuellos de botella y cómo escalar
- C) Que reduzcas los requisitos
- D) Que digas que no es posible

**12. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) La toman dos personas
- B) Afecta a dos sistemas
- C) Se puede deshacer barato, así que se decide rápido
- D) Necesita dos ADRs

**13. «Rápido» como requisito es un problema porque…**

- A) Solo aplica a bases de datos
- B) No se puede medir ni comprobar
- C) Lo decide siempre el proveedor cloud
- D) Es demasiado exigente

**14. De más control a menos gestión, el orden es…**

- A) EC2 → contenedores (ECS/EKS) → Lambda
- B) Todos dan el mismo control
- C) Contenedores → Lambda → EC2
- D) Lambda → EC2 → contenedores

**15. Amadeus, Sabre y Travelport son…**

- A) GDS
- B) OTAs
- C) PMS
- D) Pasarelas de pago

**16. ¿Qué es una SCP?**

- A) Un protocolo de red
- B) Un tipo de instancia
- C) Un servicio de colas
- D) Una política que limita lo que pueden hacer las cuentas de una organización

**17. Si te falta un dato (por ejemplo, el volumen), lo mejor es…**

- A) Inventarlo sin decirlo
- B) Parar hasta que te lo den
- C) Hacer un supuesto explícito y seguir
- D) Ignorarlo

**18. ¿Para qué sirve un channel manager?**

- A) Repartir ARI a las OTAs y recibir sus reservas
- B) Gestionar el check-in
- C) Cobrar con tarjeta
- D) Calcular las nóminas

**19. Una «partición caliente» es…**

- A) Una partición cifrada
- B) Un disco que se sobrecalienta
- C) Una partición que recibe mucho más tráfico que las demás
- D) Una tabla en memoria

**20. ¿Qué significa «pets vs cattle»?**

- A) Producción frente a desarrollo
- B) Bases de datos SQL frente a NoSQL
- C) Costes fijos frente a variables
- D) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables

**21. ¿Para qué sirve una landing zone multi-cuenta?**

- A) Aislar entornos y equipos con gobierno, seguridad y costes separados
- B) Pagar menos impuestos
- C) Evitar usar IAM
- D) Tener más regiones

**22. ¿Qué es chaos engineering?**

- A) Programar sin planificación
- B) Un patrón de base de datos
- C) Provocar fallos controlados para comprobar que el sistema resiste
- D) Borrar datos al azar en producción sin control

**23. ¿Qué es un SPOF?**

- A) Una prueba de rendimiento
- B) Un tipo de balanceador
- C) Un componente que si falla, tumba todo el sistema
- D) Una política de seguridad

**24. RevPAR es…**

- A) El número de reservas por día
- B) Ingresos por habitación disponible (ocupación × ADR)
- C) Un sistema de reservas
- D) El precio máximo de una habitación

**25. En arquitectura hexagonal, un «puerto» es…**

- A) Un puerto TCP
- B) Un servidor web
- C) Una interfaz por la que el dominio habla con el exterior
- D) Un contenedor Docker

**26. En el patrón cache-aside…**

- A) Nunca se invalida la caché
- B) La caché sustituye a la BD
- C) La app mira la caché; si no está, lee la BD y la guarda en caché
- D) La BD escribe en la caché sola

**27. ¿Qué es el vendor lock-in?**

- A) Un tipo de cifrado
- B) Dependencia de un proveedor que hace caro cambiar
- C) Un contrato de soporte
- D) Un candado de seguridad

**28. ¿Cómo cierras un diseño en la entrevista?**

- A) Borras la pizarra
- B) Resumes decisiones, trade-offs y qué mejorarías con más tiempo
- C) Pides la siguiente pregunta
- D) Dices «y ya está»

**29. ¿Qué es un diagrama ER?**

- A) Uno de entornos y regiones
- B) Uno de errores y reintentos
- C) Uno de eventos y respuestas
- D) Uno de entidades y relaciones del modelo de datos

**30. ¿Qué contiene un ADR?**

- A) Solo el diagrama final
- B) La lista de tareas del sprint
- C) El código fuente de la decisión
- D) Contexto, decisión, alternativas y consecuencias

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Contexto, restricciones, estrategia, vistas, decisiones, riesgos, glosario…
2. **D**. Si falla el cobro, se libera el stock (compensación).
3. **B**. El negocio depende de una interfaz Repositorio, no de PostgreSQL.
4. **B**. Primero te identificas; luego se comprueban tus permisos.
5. **D**. A cambio: cero servidores que gestionar y pago por uso.
6. **D**. Luego CloudTrail, escáner de secretos y OIDC en vez de claves.
7. **A**. Etiquetas, presupuestos, rightsizing, Savings Plans.
8. **A**. Con un trace ID propagado de servicio en servicio.
9. **A**. Evalúan cómo adaptas el diseño.
10. **B**. 99,99 % ≈ 52 min; 99 % ≈ 3,65 días.
11. **B**. Caché, réplicas, sharding, colas, CDN… con sus trade-offs.
12. **C**. Las irreversibles merecen análisis; las reversibles, velocidad.
13. **B**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
14. **A**. Más gestionado = menos trabajo operativo y menos control.
15. **A**. Conectan con agencias de viaje de todo el mundo.
16. **D**. Service Control Policy: ej. prohibir regiones fuera de la UE.
17. **C**. «Voy a asumir X; si cambia, ajusto esta parte».
18. **A**. Una sola integración en vez de una por OTA.
19. **C**. Elige bien la clave de partición.
20. **D**. En la nube, ganado: si falla, se reemplaza.
21. **A**. Organizations, Control Tower, SCPs.
22. **C**. Game days, Chaos Monkey, AWS Fault Injection Service.
23. **C**. Single Point of Failure. Se elimina con redundancia.
24. **B**. Métrica clave del revenue management.
25. **C**. Los adaptadores (REST, SQL, Kafka) implementan los puertos.
26. **C**. El patrón de caché más habitual.
27. **B**. Se acepta a cambio de velocidad; se mitiga donde importa.
28. **B**. Demuestra que priorizas y conoces los límites de tu diseño.
29. **D**. Cliente 1—N Pedido: cardinalidades entre entidades.
30. **D**. Architecture Decision Record: el porqué de una decisión, para quien venga después.

</details>
