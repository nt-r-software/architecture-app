# Examen tipo carnet nº 2

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. Una flecha bien dibujada en un HLD lleva…**

- A) El coste en euros
- B) Solo una línea
- C) El nombre del desarrollador
- D) Verbo y protocolo: «envía reserva (HTTPS)»

**2. Mínimo privilegio significa…**

- A) Usar un único usuario para todo
- B) Quitar todos los permisos
- C) Dar permisos de admin para no bloquear
- D) Dar solo los permisos imprescindibles

**3. Un «breaking change» en una API es…**

- A) Una mejora de rendimiento
- B) Un parche de seguridad
- C) Un cambio en los logs
- D) Un cambio que rompe a los clientes existentes

**4. Si para desplegar Pedidos hay que desplegar a la vez Pagos y Stock, tienes…**

- A) Microservicios bien hechos
- B) Un sistema event-driven
- C) Un monolito distribuido
- D) Una arquitectura serverless

**5. Proponen DDD + CQRS + event sourcing para un CRUD de 3 tablas. Es…**

- A) Sobreingeniería: la complejidad no se corresponde con el problema
- B) Lo mínimo recomendable
- C) La única forma correcta
- D) Obligatorio en la nube

**6. Escalar horizontalmente es…**

- A) Reescribir la app
- B) Cambiar de región
- C) Poner más RAM a la misma máquina
- D) Añadir más instancias iguales

**7. Para cumplir PCI-DSS con menos esfuerzo se suele…**

- A) Tokenizar la tarjeta con el proveedor de pagos y no guardarla
- B) Guardar solo el CVV
- C) Pedir la tarjeta por email
- D) Guardar la tarjeta cifrada en la BD de reservas

**8. ¿Qué es el Event Storming?**

- A) Un taller con post-its para descubrir eventos y procesos de negocio
- B) Una tormenta de eventos que tumba Kafka
- C) Un patrón de caché
- D) Un test de carga

**9. La «D» de SOLID (inversión de dependencias) dice…**

- A) Desplegar a diario
- B) Documentar cada clase
- C) Duplicar código cuando haga falta
- D) Depender de abstracciones, no de implementaciones concretas

**10. ¿Qué es una SCP?**

- A) Una política que limita lo que pueden hacer las cuentas de una organización
- B) Un servicio de colas
- C) Un tipo de instancia
- D) Un protocolo de red

**11. ¿Qué hace un API Gateway?**

- A) Hace backups
- B) Guarda los datos de la API
- C) Compila el código
- D) Punto de entrada: autenticación, rate limiting y enrutado

**12. ¿Por qué toda caché debe tener TTL?**

- A) Para que los datos caduquen y no se sirvan obsoletos para siempre
- B) Para cifrarlos
- C) Para que ocupe más memoria
- D) Porque lo exige el RGPD

**13. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) La toman dos personas
- B) Se puede deshacer barato, así que se decide rápido
- C) Afecta a dos sistemas
- D) Necesita dos ADRs

**14. YAGNI significa…**

- A) Haz todo configurable
- B) Repite el código si es más rápido
- C) Usa siempre el último framework
- D) No construyas lo que todavía no necesitas

**15. Un agregado en DDD es…**

- A) Un grupo de objetos que se cambia como una unidad consistente
- B) Una consulta SQL con GROUP BY
- C) Una tabla con muchas columnas
- D) Un microservicio

**16. ¿Qué significa la «S» de STRIDE?**

- A) Security
- B) Scaling
- C) SQL injection
- D) Spoofing (suplantación)

**17. Ante «diseña una app como Uber», lo PRIMERO es…**

- A) Decir que se hará en Kubernetes
- B) Elegir la base de datos
- C) Preguntar requisitos: usuarios, volumen, qué es crítico
- D) Dibujar los microservicios

**18. ¿Qué ventaja da GraphQL?**

- A) Es siempre más rápido que REST
- B) Sustituye a la base de datos
- C) El cliente pide exactamente los campos que necesita
- D) No necesita servidor

**19. «Rápido» como requisito es un problema porque…**

- A) No se puede medir ni comprobar
- B) Lo decide siempre el proveedor cloud
- C) Solo aplica a bases de datos
- D) Es demasiado exigente

**20. ¿Por qué se mira el p99 y no la media de latencia?**

- A) Porque es más fácil de calcular
- B) Porque la media siempre es mayor
- C) Porque la media esconde las peticiones más lentas
- D) Porque lo exige AWS

**21. ¿Qué valora más el entrevistador en un live?**

- A) Que uses muchas tecnologías
- B) Que el diagrama quede bonito
- C) Que no hagas preguntas
- D) Cómo razonas y explicas los trade-offs

**22. Una zona de disponibilidad (AZ) es…**

- A) Uno o más centros de datos aislados dentro de una región
- B) Una subred pública
- C) Un país
- D) Una cuenta de AWS

**23. Ventaja principal de los «diagramas como código» (Mermaid, PlantUML)…**

- A) Son más bonitos
- B) No necesitan leyenda
- C) Se versionan en git y se revisan junto al código
- D) Los genera la nube automáticamente

**24. Autenticación vs autorización…**

- A) Qué puedes hacer vs quién eres
- B) Son lo mismo
- C) Contraseña vs usuario
- D) Quién eres vs qué puedes hacer

**25. ¿Para qué se añade jitter a los reintentos?**

- A) Para ahorrar memoria
- B) Para cifrar las peticiones
- C) Para que los reintentos sean más rápidos
- D) Para que los clientes no reintenten todos a la vez

**26. ¿Por qué es importante la leyenda en un diagrama?**

- A) Explica qué significan colores, formas y líneas
- B) Hace que el diagrama pese menos
- C) Es obligatoria por ley
- D) Sirve para poner el logo de la empresa

**27. En Event Sourcing, ¿qué se guarda?**

- A) La secuencia de eventos que cambiaron el estado
- B) Solo los logs de error
- C) Solo el estado final
- D) Una foto diaria de la BD

**28. El teorema CAP dice que, ante una partición de red…**

- A) Hay que elegir entre SQL y NoSQL
- B) El sistema siempre se cae
- C) Se pierden todos los datos
- D) Hay que elegir entre consistencia y disponibilidad

**29. «¿Y si hay 100 veces más tráfico?» te están pidiendo…**

- A) Que reduzcas los requisitos
- B) Identificar cuellos de botella y cómo escalar
- C) Que digas que no es posible
- D) Que cambies de proveedor cloud

**30. ¿Qué es chaos engineering?**

- A) Provocar fallos controlados para comprobar que el sistema resiste
- B) Borrar datos al azar en producción sin control
- C) Un patrón de base de datos
- D) Programar sin planificación

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Así se entiende quién llama a quién y cómo.
2. **D**. Reduce el daño si una credencial se filtra.
3. **D**. Quitar o renombrar un campo. Requiere nueva versión.
4. **C**. Lo peor de los dos mundos: red y acoplamiento.
5. **A**. Complejidad accidental. KISS y YAGNI.
6. **D**. Scale out. Exige servicios sin estado.
7. **A**. Si no tocas tarjetas, el alcance de PCI se reduce mucho.
8. **A**. Eventos en naranja, comandos en azul, agregados en amarillo.
9. **D**. El negocio depende de una interfaz Repositorio, no de PostgreSQL.
10. **A**. Service Control Policy: ej. prohibir regiones fuera de la UE.
11. **D**. Kong, Amazon API Gateway, Apigee…
12. **A**. Una caché sin TTL es un bug esperando.
13. **B**. Las irreversibles merecen análisis; las reversibles, velocidad.
14. **D**. You Aren't Gonna Need It: freno a la sobreingeniería.
15. **A**. Pedido y sus líneas: todo cambio pasa por la raíz (Pedido).
16. **D**. Spoofing, Tampering, Repudiation, Information disclosure, DoS, Elevation of privilege.
17. **C**. Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.
18. **C**. Útil con muchos clientes distintos (web, móvil).
19. **A**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
20. **C**. El 1 % más lento son usuarios reales enfadados.
21. **D**. Por eso hay que pensar en voz alta.
22. **A**. Diseña multi-AZ siempre.
23. **C**. Si viven con el código, se actualizan en la misma PR.
24. **D**. Primero te identificas; luego se comprueban tus permisos.
25. **D**. Evita la estampida (thundering herd).
26. **A**. Sin leyenda, una línea discontinua puede significar cualquier cosa.
27. **A**. Como un extracto bancario: el saldo se calcula.
28. **D**. Con red partida: o respondes (A) o respondes bien (C).
29. **B**. Caché, réplicas, sharding, colas, CDN… con sus trade-offs.
30. **A**. Game days, Chaos Monkey, AWS Fault Injection Service.

</details>
