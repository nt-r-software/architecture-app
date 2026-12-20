# Examen tipo carnet nº 3

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. Una «partición caliente» es…**

- A) Un disco que se sobrecalienta
- B) Una partición cifrada
- C) Una tabla en memoria
- D) Una partición que recibe mucho más tráfico que las demás

**2. Escalar horizontalmente es…**

- A) Añadir más instancias iguales
- B) Cambiar de región
- C) Poner más RAM a la misma máquina
- D) Reescribir la app

**3. ¿Qué verbo HTTP NO es idempotente?**

- A) GET
- B) DELETE
- C) PUT
- D) POST

**4. Un agregado en DDD es…**

- A) Un microservicio
- B) Un grupo de objetos que se cambia como una unidad consistente
- C) Una tabla con muchas columnas
- D) Una consulta SQL con GROUP BY

**5. Coste silencioso típico en AWS que conviene vigilar…**

- A) Los security groups
- B) NAT Gateway y transferencia de datos
- C) Los usuarios de IAM
- D) Las etiquetas

**6. El teorema CAP dice que, ante una partición de red…**

- A) Hay que elegir entre consistencia y disponibilidad
- B) Se pierden todos los datos
- C) Hay que elegir entre SQL y NoSQL
- D) El sistema siempre se cae

**7. En Black Friday el envío de emails (síncrono) tumba el checkout. Solución…**

- A) Quitar los emails
- B) Aumentar el timeout a 60 s
- C) Pasar el envío de emails a una cola asíncrona
- D) Escalar verticalmente el servidor de email

**8. ¿Qué es CDC (Change Data Capture)?**

- A) Capturar los cambios de una BD y emitirlos como eventos
- B) Un tipo de caché
- C) Una copia de seguridad diaria
- D) Un control de calidad del código

**9. ¿Qué es un BFF?**

- A) Un backend a medida para cada tipo de frontend
- B) Una herramienta de monitorización
- C) Un framework de frontend
- D) Un tipo de base de datos

**10. El patrón outbox resuelve…**

- A) El versionado de APIs
- B) La autenticación entre servicios
- C) El cacheo de consultas
- D) Guardar un cambio y publicar su evento sin perder ninguno (dual write)

**11. «Rápido» como requisito es un problema porque…**

- A) Es demasiado exigente
- B) No se puede medir ni comprobar
- C) Solo aplica a bases de datos
- D) Lo decide siempre el proveedor cloud

**12. «Lift-and-shift» es…**

- A) Comprar un SaaS
- B) Eliminar la aplicación
- C) Rediseñar todo como microservicios
- D) Migrar a la nube tal cual, sin rediseñar

**13. Una startup de 4 personas debería empezar normalmente con…**

- A) 20 microservicios
- B) Una service mesh
- C) Un monolito (modular) bien estructurado
- D) Multi-región activo-activo

**14. ¿Qué es un stakeholder?**

- A) El jefe de proyecto únicamente
- B) Un accionista de la empresa proveedora
- C) Cualquier persona o grupo con interés o influencia en el sistema
- D) Un tipo de servidor

**15. ¿Qué significa la «A» de ACID?**

- A) Autenticación
- B) Atomicidad: todo o nada
- C) Asincronía
- D) Disponibilidad

**16. En el patrón cache-aside…**

- A) Nunca se invalida la caché
- B) La app mira la caché; si no está, lee la BD y la guarda en caché
- C) La caché sustituye a la BD
- D) La BD escribe en la caché sola

**17. ¿Para qué se hacen estimaciones (back-of-the-envelope)?**

- A) No sirven para nada
- B) Para dimensionar: peticiones/s, almacenamiento, ancho de banda
- C) Para calcular el sueldo
- D) Para impresionar con matemáticas

**18. ¿Qué significa la «S» de STRIDE?**

- A) Scaling
- B) Security
- C) SQL injection
- D) Spoofing (suplantación)

**19. En C4, un «contenedor» es…**

- A) Siempre un contenedor Docker
- B) Cualquier cosa desplegable: una app, una BD, una función
- C) Una clase Java
- D) Un bucket de S3 únicamente

**20. El patrón Strangler Fig sirve para…**

- A) Hacer pruebas de carga
- B) Escalar bases de datos
- C) Cifrar datos
- D) Migrar un legado poco a poco detrás de una fachada

**21. ¿Qué es SOA?**

- A) Un protocolo de red
- B) Un tipo de base de datos
- C) Arquitectura orientada a servicios, a menudo con un bus central (ESB)
- D) Un servicio de AWS

**22. ¿Para qué se añade jitter a los reintentos?**

- A) Para que los reintentos sean más rápidos
- B) Para cifrar las peticiones
- C) Para ahorrar memoria
- D) Para que los clientes no reintenten todos a la vez

**23. OpenID Connect añade a OAuth 2.0…**

- A) Balanceo de carga
- B) Cifrado de discos
- C) Colas de mensajes
- D) Identidad: saber quién es el usuario

**24. ¿Qué significa «pets vs cattle»?**

- A) Costes fijos frente a variables
- B) Bases de datos SQL frente a NoSQL
- C) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables
- D) Producción frente a desarrollo

**25. ¿Cuál NO es un pilar de Well-Architected?**

- A) Portabilidad
- B) Optimización de costes
- C) Sostenibilidad
- D) Fiabilidad

**26. Encuentran una clave de AWS en GitHub. Lo primero…**

- A) Borrar el commit y olvidarlo
- B) Esperar a ver si alguien la usa
- C) Hacer el repo privado
- D) Revocarla y rotarla inmediatamente

**27. Según la ley de Conway…**

- A) Todo sistema tiende al desorden
- B) Los sistemas reflejan la estructura de comunicación de la organización
- C) Añadir gente a un proyecto retrasado lo retrasa más
- D) Cada 18 meses se duplica la potencia de cómputo

**28. Degradación elegante significa…**

- A) Quitar funcionalidades cada versión
- B) Bajar la calidad de las imágenes siempre
- C) Seguir dando lo principal aunque falle algo secundario
- D) Que el sistema se apague poco a poco

**29. ¿Qué es una capa anticorrupción (ACL)?**

- A) Una lista de control de acceso de red
- B) Un firewall de aplicaciones
- C) Un antivirus
- D) Un traductor que protege tu modelo del modelo de otro sistema

**30. ¿Qué hace el sharding?**

- A) Reparte los datos entre varios servidores según una clave
- B) Borra datos antiguos
- C) Copia la BD entera en otro servidor
- D) Comprime las tablas

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Elige bien la clave de partición.
2. **A**. Scale out. Exige servicios sin estado.
3. **D**. Repetir un POST puede crear dos recursos. Se soluciona con Idempotency-Key.
4. **B**. Pedido y sus líneas: todo cambio pasa por la raíz (Pedido).
5. **B**. ~32 $/mes por NAT más el tráfico procesado.
6. **A**. Con red partida: o respondes (A) o respondes bien (C).
7. **C**. Lo no crítico, asíncrono: el checkout no debe depender del email.
8. **A**. Debezium lee el log de la BD y publica en Kafka.
9. **A**. Backend for Frontend: uno para móvil, otro para web.
10. **D**. Evento y cambio en la misma transacción; otro proceso publica.
11. **B**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
12. **D**. Rehost, una de las 7 R.
13. **C**. «Monolith first»: extrae servicios cuando conozcas el dominio.
14. **C**. Negocio, usuarios, seguridad, operaciones, legal… todos tienen algo que decir.
15. **B**. Atomicidad, Consistencia, Aislamiento, Durabilidad.
16. **B**. El patrón de caché más habitual.
17. **B**. Los números guían decisiones: ¿hace falta sharding?, ¿caché?
18. **D**. Spoofing, Tampering, Repudiation, Information disclosure, DoS, Elevation of privilege.
19. **B**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
20. **D**. Nunca el big bang rewrite.
21. **C**. Precursora de los microservicios, con servicios más grandes y bus central.
22. **D**. Evita la estampida (thundering herd).
23. **D**. OAuth autoriza; OIDC autentica.
24. **C**. En la nube, ganado: si falla, se reemplaza.
25. **A**. La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.
26. **D**. Luego CloudTrail, escáner de secretos y OIDC en vez de claves.
27. **B**. Tres equipos tienden a producir tres componentes. Por eso arquitectura y organización van juntas.
28. **C**. Sin recomendaciones, la tienda sigue vendiendo.
29. **D**. Típica al integrarse con legados.
30. **A**. Escala escrituras horizontalmente.

</details>
