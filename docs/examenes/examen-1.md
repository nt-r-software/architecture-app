# Examen tipo carnet nº 1

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. Los tres pilares de la observabilidad son…**

- A) Dev, pre y pro
- B) Alertas, dashboards y emails
- C) CPU, RAM y disco
- D) Métricas, logs y trazas

**2. ¿Para qué sirve un channel manager?**

- A) Gestionar el check-in
- B) Calcular las nóminas
- C) Cobrar con tarjeta
- D) Repartir ARI a las OTAs y recibir sus reservas

**3. Un arquitecto empresarial se centra en…**

- A) Programar el frontend
- B) El conjunto de sistemas de toda la empresa y su alineación con la estrategia
- C) La configuración de un servidor concreto
- D) El código de una sola clase

**4. Un JWT…**

- A) Solo funciona en AWS
- B) Está firmado, pero cualquiera puede leer su contenido
- C) Está siempre cifrado
- D) Guarda la contraseña del usuario

**5. RevPAR es…**

- A) Un sistema de reservas
- B) El precio máximo de una habitación
- C) El número de reservas por día
- D) Ingresos por habitación disponible (ocupación × ADR)

**6. ¿Qué consigues con hexagonal / clean architecture?**

- A) Eliminar la necesidad de tests
- B) Usar solo microservicios
- C) Que la app vaya más rápido
- D) Que el dominio no dependa de frameworks ni de la base de datos

**7. ¿Qué significa STAR en las preguntas de experiencia?**

- A) Situación, Tarea, Acción, Resultado
- B) Seguridad, Test, API, Red
- C) Sistema, Tiempo, Arquitectura, Riesgo
- D) Start, Test, Apply, Review

**8. En C4, un «contenedor» es…**

- A) Cualquier cosa desplegable: una app, una BD, una función
- B) Un bucket de S3 únicamente
- C) Siempre un contenedor Docker
- D) Una clase Java

**9. Escalar horizontalmente es…**

- A) Añadir más instancias iguales
- B) Reescribir la app
- C) Cambiar de región
- D) Poner más RAM a la misma máquina

**10. Para «dar el pego» con la jerga, lo importante es…**

- A) Usar el máximo de siglas posible
- B) Usar cada término solo si sabes explicarlo con un ejemplo
- C) Evitar cualquier término técnico
- D) Hablar solo en inglés

**11. ¿Para qué sirve una DLQ?**

- A) Cifrar mensajes
- B) Guardar los mensajes que fallan repetidamente para revisarlos
- C) Acelerar la cola principal
- D) Borrar mensajes antiguos

**12. ¿Qué significa la «S» de STRIDE?**

- A) Security
- B) SQL injection
- C) Spoofing (suplantación)
- D) Scaling

**13. ¿Por qué es importante la leyenda en un diagrama?**

- A) Hace que el diagrama pese menos
- B) Explica qué significan colores, formas y líneas
- C) Sirve para poner el logo de la empresa
- D) Es obligatoria por ley

**14. ¿Cuándo encaja mejor gRPC?**

- A) Comunicación interna entre servicios, rápida y tipada
- B) Guardar ficheros
- C) Enviar emails
- D) APIs públicas para navegadores sin proxy

**15. Coste silencioso típico en AWS que conviene vigilar…**

- A) NAT Gateway y transferencia de datos
- B) Los usuarios de IAM
- C) Las etiquetas
- D) Los security groups

**16. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 404
- B) 401
- C) 500
- D) 403

**17. ¿Por qué se mira el p99 y no la media de latencia?**

- A) Porque la media siempre es mayor
- B) Porque es más fácil de calcular
- C) Porque la media esconde las peticiones más lentas
- D) Porque lo exige AWS

**18. ¿Qué es chaos engineering?**

- A) Provocar fallos controlados para comprobar que el sistema resiste
- B) Programar sin planificación
- C) Borrar datos al azar en producción sin control
- D) Un patrón de base de datos

**19. ¿Qué es Zero Trust?**

- A) Desconectar internet
- B) No confiar en ningún proveedor cloud
- C) No confiar por estar dentro de la red: verificar cada petición
- D) No usar contraseñas

**20. El patrón outbox resuelve…**

- A) El cacheo de consultas
- B) La autenticación entre servicios
- C) El versionado de APIs
- D) Guardar un cambio y publicar su evento sin perder ninguno (dual write)

**21. Mínimo privilegio significa…**

- A) Dar solo los permisos imprescindibles
- B) Dar permisos de admin para no bloquear
- C) Usar un único usuario para todo
- D) Quitar todos los permisos

**22. ¿Qué hace un circuit breaker?**

- A) Corta la luz del servidor
- B) Reinicia la base de datos
- C) Deja de llamar temporalmente a un servicio que falla
- D) Cifra el tráfico

**23. ¿Cuál es la causa típica del overbooking entre canales?**

- A) Usar REST en vez de SOAP
- B) Demasiada caché en el navegador
- C) ARI desactualizado: un canal vende lo que ya no está libre
- D) Tener muchas habitaciones

**24. 99,9 % de disponibilidad anual equivale aproximadamente a…**

- A) 3,6 días al año
- B) 8,7 horas de caída al año
- C) 5 minutos al año
- D) 52 minutos al año

**25. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) La toman dos personas
- B) Afecta a dos sistemas
- C) Se puede deshacer barato, así que se decide rápido
- D) Necesita dos ADRs

**26. «Rápido» como requisito es un problema porque…**

- A) Lo decide siempre el proveedor cloud
- B) Solo aplica a bases de datos
- C) No se puede medir ni comprobar
- D) Es demasiado exigente

**27. De más control a menos gestión, el orden es…**

- A) Todos dan el mismo control
- B) EC2 → contenedores (ECS/EKS) → Lambda
- C) Contenedores → Lambda → EC2
- D) Lambda → EC2 → contenedores

**28. ¿Qué es una SCP?**

- A) Un servicio de colas
- B) Una política que limita lo que pueden hacer las cuentas de una organización
- C) Un protocolo de red
- D) Un tipo de instancia

**29. ¿Qué es FinOps?**

- A) Un tipo de base de datos
- B) Un servicio de contabilidad de AWS
- C) Un lenguaje de programación financiero
- D) Gestionar y optimizar el coste de la nube entre técnicos y finanzas

**30. Una «partición caliente» es…**

- A) Una tabla en memoria
- B) Una partición cifrada
- C) Un disco que se sobrecalienta
- D) Una partición que recibe mucho más tráfico que las demás

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. OpenTelemetry cubre los tres.
2. **D**. Una sola integración en vez de una por OTA.
3. **B**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
4. **B**. Nunca metas secretos en un JWT.
5. **D**. Métrica clave del revenue management.
6. **D**. Puedes cambiar la BD o probar el negocio sin infraestructura.
7. **A**. Con números en el resultado.
8. **A**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
9. **A**. Scale out. Exige servicios sin estado.
10. **B**. La jerga sin fondo se detecta en la segunda pregunta.
11. **B**. Evita que un mensaje veneno bloquee la cola. Ponle alarma.
12. **C**. Spoofing, Tampering, Repudiation, Information disclosure, DoS, Elevation of privilege.
13. **B**. Sin leyenda, una línea discontinua puede significar cualquier cosa.
14. **A**. Protobuf + HTTP/2: rápido y con contrato fuerte.
15. **A**. ~32 $/mes por NAT más el tráfico procesado.
16. **D**. 401 = no autenticado; 403 = autenticado sin permiso.
17. **C**. El 1 % más lento son usuarios reales enfadados.
18. **A**. Game days, Chaos Monkey, AWS Fault Injection Service.
19. **C**. Cada llamada se autentica y autoriza.
20. **D**. Evento y cambio en la misma transacción; otro proceso publica.
21. **A**. Reduce el daño si una credencial se filtra.
22. **C**. Evita fallos en cascada y da un fallback.
23. **C**. Sincronización rápida del inventario y descuento atómico en el CRS.
24. **B**. 99,99 % ≈ 52 min; 99 % ≈ 3,65 días.
25. **C**. Las irreversibles merecen análisis; las reversibles, velocidad.
26. **C**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
27. **B**. Más gestionado = menos trabajo operativo y menos control.
28. **B**. Service Control Policy: ej. prohibir regiones fuera de la UE.
29. **D**. Etiquetas, presupuestos, rightsizing, Savings Plans.
30. **D**. Elige bien la clave de partición.

</details>
