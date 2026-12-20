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

**4. Para «dar el pego» con la jerga, lo importante es…**

- A) Usar el máximo de siglas posible
- B) Evitar cualquier término técnico
- C) Usar cada término solo si sabes explicarlo con un ejemplo
- D) Hablar solo en inglés

**5. Un agregado en DDD es…**

- A) Un grupo de objetos que se cambia como una unidad consistente
- B) Un microservicio
- C) Una tabla con muchas columnas
- D) Una consulta SQL con GROUP BY

**6. Un diagrama de despliegue muestra…**

- A) Las clases y sus métodos
- B) Las historias de usuario
- C) El orden de las llamadas
- D) Dónde se ejecuta cada pieza: red, zonas, servidores, clúster

**7. Ventaja principal de los «diagramas como código» (Mermaid, PlantUML)…**

- A) Se versionan en git y se revisan junto al código
- B) Los genera la nube automáticamente
- C) No necesitan leyenda
- D) Son más bonitos

**8. Una característica clave de los microservicios es…**

- A) Despliegue independiente y datos propios de cada servicio
- B) Todos comparten la misma base de datos
- C) Están escritos en el mismo lenguaje
- D) Se despliegan siempre juntos

**9. Consistencia eventual significa…**

- A) Solo hay consistencia en eventos
- B) Se pierde un dato de vez en cuando
- C) Los datos nunca son consistentes
- D) Todos verán el mismo dato, pero no necesariamente al instante

**10. Look-to-book de 1000:1 significa que…**

- A) Hay 1000 búsquedas por cada reserva: necesitas caché
- B) La web tarda 1000 ms
- C) Hay 1000 reservas por búsqueda
- D) Hay 1000 hoteles

**11. El patrón bulkhead consiste en…**

- A) Cachear en el navegador
- B) Comprimir datos
- C) Unir servicios en uno
- D) Aislar recursos para que un fallo no afecte a todo

**12. ¿Para qué se añade jitter a los reintentos?**

- A) Para que los clientes no reintenten todos a la vez
- B) Para ahorrar memoria
- C) Para que los reintentos sean más rápidos
- D) Para cifrar las peticiones

**13. La estrategia de DR más barata (y con más RTO) es…**

- A) Multi-región activo-activo
- B) Backup & restore
- C) Warm standby
- D) Pilot light

**14. En C4, un «contenedor» es…**

- A) Un bucket de S3 únicamente
- B) Una clase Java
- C) Siempre un contenedor Docker
- D) Cualquier cosa desplegable: una app, una BD, una función

**15. ¿Qué es una SCP?**

- A) Una política que limita lo que pueden hacer las cuentas de una organización
- B) Un protocolo de red
- C) Un tipo de instancia
- D) Un servicio de colas

**16. ¿Qué hace un API Gateway?**

- A) Guarda los datos de la API
- B) Hace backups
- C) Compila el código
- D) Punto de entrada: autenticación, rate limiting y enrutado

**17. ¿Por qué toda caché debe tener TTL?**

- A) Para cifrarlos
- B) Porque lo exige el RGPD
- C) Para que los datos caduquen y no se sirvan obsoletos para siempre
- D) Para que ocupe más memoria

**18. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) La toman dos personas
- B) Necesita dos ADRs
- C) Se puede deshacer barato, así que se decide rápido
- D) Afecta a dos sistemas

**19. YAGNI significa…**

- A) No construyas lo que todavía no necesitas
- B) Haz todo configurable
- C) Repite el código si es más rápido
- D) Usa siempre el último framework

**20. Amadeus, Sabre y Travelport son…**

- A) OTAs
- B) Pasarelas de pago
- C) GDS
- D) PMS

**21. ¿Qué significa la «S» de STRIDE?**

- A) Security
- B) SQL injection
- C) Scaling
- D) Spoofing (suplantación)

**22. Ante «diseña una app como Uber», lo PRIMERO es…**

- A) Preguntar requisitos: usuarios, volumen, qué es crítico
- B) Decir que se hará en Kubernetes
- C) Dibujar los microservicios
- D) Elegir la base de datos

**23. Para cumplir PCI-DSS con menos esfuerzo se suele…**

- A) Guardar la tarjeta cifrada en la BD de reservas
- B) Pedir la tarjeta por email
- C) Tokenizar la tarjeta con el proveedor de pagos y no guardarla
- D) Guardar solo el CVV

**24. «Rápido» como requisito es un problema porque…**

- A) Es demasiado exigente
- B) Solo aplica a bases de datos
- C) Lo decide siempre el proveedor cloud
- D) No se puede medir ni comprobar

**25. ¿Por qué se mira el p99 y no la media de latencia?**

- A) Porque la media siempre es mayor
- B) Porque lo exige AWS
- C) Porque es más fácil de calcular
- D) Porque la media esconde las peticiones más lentas

**26. Escalar horizontalmente es…**

- A) Añadir más instancias iguales
- B) Reescribir la app
- C) Poner más RAM a la misma máquina
- D) Cambiar de región

**27. Una zona de disponibilidad (AZ) es…**

- A) Uno o más centros de datos aislados dentro de una región
- B) Una cuenta de AWS
- C) Un país
- D) Una subred pública

**28. ¿Qué sistema tiene el inventario y las reservas de TODA la cadena?**

- A) GDS
- B) CRM
- C) PMS
- D) CRS

**29. Autenticación vs autorización…**

- A) Qué puedes hacer vs quién eres
- B) Quién eres vs qué puedes hacer
- C) Contraseña vs usuario
- D) Son lo mismo

**30. En un acortador de URLs, ¿qué domina normalmente?**

- A) Las lecturas (redirecciones) sobre las escrituras
- B) Los pagos
- C) Las subidas de vídeo
- D) Las escrituras sobre las lecturas

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Modelas para las consultas.
2. **D**. RTO es el tiempo de recuperación.
3. **D**. Útil con muchos clientes distintos (web, móvil).
4. **C**. La jerga sin fondo se detecta en la segunda pregunta.
5. **A**. Pedido y sus líneas: todo cambio pasa por la raíz (Pedido).
6. **D**. La vista física: VPC, subredes, AZ, balanceador, nodos.
7. **A**. Si viven con el código, se actualizan en la misma PR.
8. **A**. Database per service y despliegue independiente.
9. **D**. Aceptable para likes; no para saldos.
10. **A**. Las búsquedas no deben ir contra el CRS directamente.
11. **D**. Como los compartimentos estancos de un barco.
12. **A**. Evita la estampida (thundering herd).
13. **B**. Orden de coste: backup & restore < pilot light < warm standby < activo-activo.
14. **D**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
15. **A**. Service Control Policy: ej. prohibir regiones fuera de la UE.
16. **D**. Kong, Amazon API Gateway, Apigee…
17. **C**. Una caché sin TTL es un bug esperando.
18. **C**. Las irreversibles merecen análisis; las reversibles, velocidad.
19. **A**. You Aren't Gonna Need It: freno a la sobreingeniería.
20. **C**. Conectan con agencias de viaje de todo el mundo.
21. **D**. Spoofing, Tampering, Repudiation, Information disclosure, DoS, Elevation of privilege.
22. **A**. Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.
23. **C**. Si no tocas tarjetas, el alcance de PCI se reduce mucho.
24. **D**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
25. **D**. El 1 % más lento son usuarios reales enfadados.
26. **A**. Scale out. Exige servicios sin estado.
27. **A**. Diseña multi-AZ siempre.
28. **D**. El PMS es de cada hotel; el CRS es central.
29. **B**. Primero te identificas; luego se comprueban tus permisos.
30. **A**. Ratio lectura/escritura alto → caché y réplicas.

</details>
