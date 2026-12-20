# Examen tipo carnet nº 2

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. En NoSQL (ej. DynamoDB) el modelo se diseña a partir de…**

- A) El tamaño del disco
- B) La normalización a tercera forma normal
- C) El diagrama de clases
- D) Los patrones de acceso (qué consultas se harán)

**2. RPO significa…**

- A) Coste por hora
- B) Peticiones por segundo
- C) Cuánto tardas en recuperarte
- D) Cuántos datos (en tiempo) puedes permitirte perder

**3. ¿Qué ventaja da GraphQL?**

- A) No necesita servidor
- B) Es siempre más rápido que REST
- C) Sustituye a la base de datos
- D) El cliente pide exactamente los campos que necesita

**4. Un agregado en DDD es…**

- A) Una tabla con muchas columnas
- B) Un microservicio
- C) Un grupo de objetos que se cambia como una unidad consistente
- D) Una consulta SQL con GROUP BY

**5. Un diagrama de despliegue muestra…**

- A) Dónde se ejecuta cada pieza: red, zonas, servidores, clúster
- B) Las historias de usuario
- C) El orden de las llamadas
- D) Las clases y sus métodos

**6. Ventaja principal de los «diagramas como código» (Mermaid, PlantUML)…**

- A) No necesitan leyenda
- B) Los genera la nube automáticamente
- C) Son más bonitos
- D) Se versionan en git y se revisan junto al código

**7. Una característica clave de los microservicios es…**

- A) Despliegue independiente y datos propios de cada servicio
- B) Están escritos en el mismo lenguaje
- C) Se despliegan siempre juntos
- D) Todos comparten la misma base de datos

**8. Consistencia eventual significa…**

- A) Todos verán el mismo dato, pero no necesariamente al instante
- B) Los datos nunca son consistentes
- C) Se pierde un dato de vez en cuando
- D) Solo hay consistencia en eventos

**9. ¿Qué significa STAR en las preguntas de experiencia?**

- A) Seguridad, Test, API, Red
- B) Start, Test, Apply, Review
- C) Sistema, Tiempo, Arquitectura, Riesgo
- D) Situación, Tarea, Acción, Resultado

**10. El patrón bulkhead consiste en…**

- A) Aislar recursos para que un fallo no afecte a todo
- B) Cachear en el navegador
- C) Comprimir datos
- D) Unir servicios en uno

**11. ¿Para qué se añade jitter a los reintentos?**

- A) Para ahorrar memoria
- B) Para que los reintentos sean más rápidos
- C) Para cifrar las peticiones
- D) Para que los clientes no reintenten todos a la vez

**12. La estrategia de DR más barata (y con más RTO) es…**

- A) Backup & restore
- B) Pilot light
- C) Multi-región activo-activo
- D) Warm standby

**13. En C4, un «contenedor» es…**

- A) Siempre un contenedor Docker
- B) Cualquier cosa desplegable: una app, una BD, una función
- C) Una clase Java
- D) Un bucket de S3 únicamente

**14. ¿Qué es una SCP?**

- A) Un servicio de colas
- B) Un protocolo de red
- C) Un tipo de instancia
- D) Una política que limita lo que pueden hacer las cuentas de una organización

**15. ¿Qué hace un API Gateway?**

- A) Punto de entrada: autenticación, rate limiting y enrutado
- B) Compila el código
- C) Guarda los datos de la API
- D) Hace backups

**16. ¿Por qué toda caché debe tener TTL?**

- A) Para que ocupe más memoria
- B) Para cifrarlos
- C) Porque lo exige el RGPD
- D) Para que los datos caduquen y no se sirvan obsoletos para siempre

**17. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) Necesita dos ADRs
- B) Afecta a dos sistemas
- C) Se puede deshacer barato, así que se decide rápido
- D) La toman dos personas

**18. YAGNI significa…**

- A) Usa siempre el último framework
- B) Haz todo configurable
- C) No construyas lo que todavía no necesitas
- D) Repite el código si es más rápido

**19. «¿Y si hay 100 veces más tráfico?» te están pidiendo…**

- A) Identificar cuellos de botella y cómo escalar
- B) Que digas que no es posible
- C) Que cambies de proveedor cloud
- D) Que reduzcas los requisitos

**20. Ante «diseña una app como Uber», lo PRIMERO es…**

- A) Dibujar los microservicios
- B) Decir que se hará en Kubernetes
- C) Preguntar requisitos: usuarios, volumen, qué es crítico
- D) Elegir la base de datos

**21. ¿Cómo cierras un diseño en la entrevista?**

- A) Dices «y ya está»
- B) Pides la siguiente pregunta
- C) Borras la pizarra
- D) Resumes decisiones, trade-offs y qué mejorarías con más tiempo

**22. «Rápido» como requisito es un problema porque…**

- A) No se puede medir ni comprobar
- B) Lo decide siempre el proveedor cloud
- C) Es demasiado exigente
- D) Solo aplica a bases de datos

**23. ¿Por qué se mira el p99 y no la media de latencia?**

- A) Porque es más fácil de calcular
- B) Porque lo exige AWS
- C) Porque la media esconde las peticiones más lentas
- D) Porque la media siempre es mayor

**24. Escalar horizontalmente es…**

- A) Poner más RAM a la misma máquina
- B) Reescribir la app
- C) Cambiar de región
- D) Añadir más instancias iguales

**25. Una zona de disponibilidad (AZ) es…**

- A) Una subred pública
- B) Una cuenta de AWS
- C) Un país
- D) Uno o más centros de datos aislados dentro de una región

**26. Mínimo privilegio significa…**

- A) Dar solo los permisos imprescindibles
- B) Quitar todos los permisos
- C) Dar permisos de admin para no bloquear
- D) Usar un único usuario para todo

**27. SLO vs SLA…**

- A) SLO es el objetivo interno; SLA el acuerdo con el cliente con penalización
- B) SLA es interno y SLO externo
- C) Son lo mismo
- D) SLO mide coste y SLA latencia

**28. ¿Por qué es importante la leyenda en un diagrama?**

- A) Hace que el diagrama pese menos
- B) Sirve para poner el logo de la empresa
- C) Es obligatoria por ley
- D) Explica qué significan colores, formas y líneas

**29. En Event Sourcing, ¿qué se guarda?**

- A) Solo el estado final
- B) La secuencia de eventos que cambiaron el estado
- C) Una foto diaria de la BD
- D) Solo los logs de error

**30. El teorema CAP dice que, ante una partición de red…**

- A) Hay que elegir entre consistencia y disponibilidad
- B) Hay que elegir entre SQL y NoSQL
- C) El sistema siempre se cae
- D) Se pierden todos los datos

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Modelas para las consultas.
2. **D**. RTO es el tiempo de recuperación.
3. **D**. Útil con muchos clientes distintos (web, móvil).
4. **C**. Pedido y sus líneas: todo cambio pasa por la raíz (Pedido).
5. **A**. La vista física: VPC, subredes, AZ, balanceador, nodos.
6. **D**. Si viven con el código, se actualizan en la misma PR.
7. **A**. Database per service y despliegue independiente.
8. **A**. Aceptable para likes; no para saldos.
9. **D**. Con números en el resultado.
10. **A**. Como los compartimentos estancos de un barco.
11. **D**. Evita la estampida (thundering herd).
12. **A**. Orden de coste: backup & restore < pilot light < warm standby < activo-activo.
13. **B**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
14. **D**. Service Control Policy: ej. prohibir regiones fuera de la UE.
15. **A**. Kong, Amazon API Gateway, Apigee…
16. **D**. Una caché sin TTL es un bug esperando.
17. **C**. Las irreversibles merecen análisis; las reversibles, velocidad.
18. **C**. You Aren't Gonna Need It: freno a la sobreingeniería.
19. **A**. Caché, réplicas, sharding, colas, CDN… con sus trade-offs.
20. **C**. Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.
21. **D**. Demuestra que priorizas y conoces los límites de tu diseño.
22. **A**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
23. **C**. El 1 % más lento son usuarios reales enfadados.
24. **D**. Scale out. Exige servicios sin estado.
25. **D**. Diseña multi-AZ siempre.
26. **A**. Reduce el daño si una credencial se filtra.
27. **A**. El SLO suele ser más exigente que el SLA.
28. **D**. Sin leyenda, una línea discontinua puede significar cualquier cosa.
29. **B**. Como un extracto bancario: el saldo se calcula.
30. **A**. Con red partida: o respondes (A) o respondes bien (C).

</details>
