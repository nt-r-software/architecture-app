# Examen tipo carnet nº 1

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. Los tres pilares de la observabilidad son…**

- A) Dev, pre y pro
- B) Alertas, dashboards y emails
- C) CPU, RAM y disco
- D) Métricas, logs y trazas

**2. Un arquitecto empresarial se centra en…**

- A) El código de una sola clase
- B) Programar el frontend
- C) La configuración de un servidor concreto
- D) El conjunto de sistemas de toda la empresa y su alineación con la estrategia

**3. Un JWT…**

- A) Solo funciona en AWS
- B) Está firmado, pero cualquiera puede leer su contenido
- C) Guarda la contraseña del usuario
- D) Está siempre cifrado

**4. ¿Cómo cierras un diseño en la entrevista?**

- A) Borras la pizarra
- B) Resumes decisiones, trade-offs y qué mejorarías con más tiempo
- C) Dices «y ya está»
- D) Pides la siguiente pregunta

**5. ¿Qué consigues con hexagonal / clean architecture?**

- A) Usar solo microservicios
- B) Que la app vaya más rápido
- C) Eliminar la necesidad de tests
- D) Que el dominio no dependa de frameworks ni de la base de datos

**6. ¿Qué significa STAR en las preguntas de experiencia?**

- A) Seguridad, Test, API, Red
- B) Start, Test, Apply, Review
- C) Sistema, Tiempo, Arquitectura, Riesgo
- D) Situación, Tarea, Acción, Resultado

**7. En C4, un «contenedor» es…**

- A) Cualquier cosa desplegable: una app, una BD, una función
- B) Una clase Java
- C) Siempre un contenedor Docker
- D) Un bucket de S3 únicamente

**8. Escalar horizontalmente es…**

- A) Añadir más instancias iguales
- B) Cambiar de región
- C) Poner más RAM a la misma máquina
- D) Reescribir la app

**9. ¿Para qué sirve una DLQ?**

- A) Guardar los mensajes que fallan repetidamente para revisarlos
- B) Cifrar mensajes
- C) Borrar mensajes antiguos
- D) Acelerar la cola principal

**10. ¿Qué significa la «S» de STRIDE?**

- A) Security
- B) Spoofing (suplantación)
- C) Scaling
- D) SQL injection

**11. ¿Por qué es importante la leyenda en un diagrama?**

- A) Hace que el diagrama pese menos
- B) Explica qué significan colores, formas y líneas
- C) Es obligatoria por ley
- D) Sirve para poner el logo de la empresa

**12. ¿Cuándo encaja mejor gRPC?**

- A) APIs públicas para navegadores sin proxy
- B) Enviar emails
- C) Comunicación interna entre servicios, rápida y tipada
- D) Guardar ficheros

**13. Coste silencioso típico en AWS que conviene vigilar…**

- A) Las etiquetas
- B) NAT Gateway y transferencia de datos
- C) Los security groups
- D) Los usuarios de IAM

**14. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 403
- B) 500
- C) 404
- D) 401

**15. ¿Por qué se mira el p99 y no la media de latencia?**

- A) Porque la media esconde las peticiones más lentas
- B) Porque es más fácil de calcular
- C) Porque lo exige AWS
- D) Porque la media siempre es mayor

**16. ¿Qué es chaos engineering?**

- A) Borrar datos al azar en producción sin control
- B) Programar sin planificación
- C) Un patrón de base de datos
- D) Provocar fallos controlados para comprobar que el sistema resiste

**17. ¿Qué es Zero Trust?**

- A) Desconectar internet
- B) No confiar en ningún proveedor cloud
- C) No confiar por estar dentro de la red: verificar cada petición
- D) No usar contraseñas

**18. El patrón outbox resuelve…**

- A) Guardar un cambio y publicar su evento sin perder ninguno (dual write)
- B) La autenticación entre servicios
- C) El cacheo de consultas
- D) El versionado de APIs

**19. ¿Qué hace un circuit breaker?**

- A) Reinicia la base de datos
- B) Corta la luz del servidor
- C) Deja de llamar temporalmente a un servicio que falla
- D) Cifra el tráfico

**20. Te preguntan algo que no sabes. Lo mejor es…**

- A) Cambiar de tema
- B) Inventarte una respuesta segura
- C) Quedarte en silencio
- D) Decirlo y razonar en voz alta desde principios

**21. 99,9 % de disponibilidad anual equivale aproximadamente a…**

- A) 8,7 horas de caída al año
- B) 52 minutos al año
- C) 5 minutos al año
- D) 3,6 días al año

**22. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) La toman dos personas
- B) Necesita dos ADRs
- C) Se puede deshacer barato, así que se decide rápido
- D) Afecta a dos sistemas

**23. «Rápido» como requisito es un problema porque…**

- A) Solo aplica a bases de datos
- B) Es demasiado exigente
- C) No se puede medir ni comprobar
- D) Lo decide siempre el proveedor cloud

**24. ¿Qué es una SCP?**

- A) Un protocolo de red
- B) Una política que limita lo que pueden hacer las cuentas de una organización
- C) Un servicio de colas
- D) Un tipo de instancia

**25. Una «partición caliente» es…**

- A) Un disco que se sobrecalienta
- B) Una tabla en memoria
- C) Una partición que recibe mucho más tráfico que las demás
- D) Una partición cifrada

**26. ¿Para qué sirve una landing zone multi-cuenta?**

- A) Evitar usar IAM
- B) Tener más regiones
- C) Aislar entornos y equipos con gobierno, seguridad y costes separados
- D) Pagar menos impuestos

**27. La deuda técnica…**

- A) Es el coste de las licencias
- B) Son atajos que habrá que pagar después con trabajo extra
- C) Son bugs de seguridad únicamente
- D) Es el dinero que se debe al proveedor

**28. ¿Qué es un SPOF?**

- A) Una política de seguridad
- B) Un componente que si falla, tumba todo el sistema
- C) Una prueba de rendimiento
- D) Un tipo de balanceador

**29. En arquitectura hexagonal, un «puerto» es…**

- A) Un contenedor Docker
- B) Un puerto TCP
- C) Un servidor web
- D) Una interfaz por la que el dominio habla con el exterior

**30. En el patrón cache-aside…**

- A) La caché sustituye a la BD
- B) Nunca se invalida la caché
- C) La BD escribe en la caché sola
- D) La app mira la caché; si no está, lee la BD y la guarda en caché

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. OpenTelemetry cubre los tres.
2. **D**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
3. **B**. Nunca metas secretos en un JWT.
4. **B**. Demuestra que priorizas y conoces los límites de tu diseño.
5. **D**. Puedes cambiar la BD o probar el negocio sin infraestructura.
6. **D**. Con números en el resultado.
7. **A**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
8. **A**. Scale out. Exige servicios sin estado.
9. **A**. Evita que un mensaje veneno bloquee la cola. Ponle alarma.
10. **B**. Spoofing, Tampering, Repudiation, Information disclosure, DoS, Elevation of privilege.
11. **B**. Sin leyenda, una línea discontinua puede significar cualquier cosa.
12. **C**. Protobuf + HTTP/2: rápido y con contrato fuerte.
13. **B**. ~32 $/mes por NAT más el tráfico procesado.
14. **A**. 401 = no autenticado; 403 = autenticado sin permiso.
15. **A**. El 1 % más lento son usuarios reales enfadados.
16. **D**. Game days, Chaos Monkey, AWS Fault Injection Service.
17. **C**. Cada llamada se autentica y autoriza.
18. **A**. Evento y cambio en la misma transacción; otro proceso publica.
19. **C**. Evita fallos en cascada y da un fallback.
20. **D**. Inventar se nota; razonar puntúa.
21. **A**. 99,99 % ≈ 52 min; 99 % ≈ 3,65 días.
22. **C**. Las irreversibles merecen análisis; las reversibles, velocidad.
23. **C**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
24. **B**. Service Control Policy: ej. prohibir regiones fuera de la UE.
25. **C**. Elige bien la clave de partición.
26. **C**. Organizations, Control Tower, SCPs.
27. **B**. Se registra, se prioriza y se paga poco a poco.
28. **B**. Single Point of Failure. Se elimina con redundancia.
29. **D**. Los adaptadores (REST, SQL, Kafka) implementan los puertos.
30. **D**. El patrón de caché más habitual.

</details>
