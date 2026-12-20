# Examen tipo carnet nº 4

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. ¿Qué ventaja da GraphQL?**

- A) Es siempre más rápido que REST
- B) Sustituye a la base de datos
- C) No necesita servidor
- D) El cliente pide exactamente los campos que necesita

**2. ¿Qué debería indicar cada flecha de un diagrama de contenedores?**

- A) Solo el color del equipo
- B) Nada, las flechas se explican solas
- C) Qué hace y con qué protocolo (ej.: «Envía pedidos [HTTPS/JSON]»)
- D) El coste mensual

**3. Coste silencioso típico en AWS que conviene vigilar…**

- A) Los usuarios de IAM
- B) Las etiquetas
- C) NAT Gateway y transferencia de datos
- D) Los security groups

**4. ¿Qué es un SPOF?**

- A) Una política de seguridad
- B) Una prueba de rendimiento
- C) Un tipo de balanceador
- D) Un componente que si falla, tumba todo el sistema

**5. ¿Qué es CDC (Change Data Capture)?**

- A) Un control de calidad del código
- B) Un tipo de caché
- C) Capturar los cambios de una BD y emitirlos como eventos
- D) Una copia de seguridad diaria

**6. «Lift-and-shift» es…**

- A) Comprar un SaaS
- B) Eliminar la aplicación
- C) Rediseñar todo como microservicios
- D) Migrar a la nube tal cual, sin rediseñar

**7. ¿Cuál NO es un pilar de Well-Architected?**

- A) Optimización de costes
- B) Sostenibilidad
- C) Fiabilidad
- D) Portabilidad

**8. ¿Por qué toda caché debe tener TTL?**

- A) Para que ocupe más memoria
- B) Porque lo exige el RGPD
- C) Para cifrarlos
- D) Para que los datos caduquen y no se sirvan obsoletos para siempre

**9. 10 millones de peticiones al día son aproximadamente…**

- A) 10 000 por segundo
- B) 1 millón por segundo
- C) 1 por segundo
- D) Unas 115 peticiones por segundo de media

**10. En arquitectura hexagonal, un «puerto» es…**

- A) Un contenedor Docker
- B) Un servidor web
- C) Un puerto TCP
- D) Una interfaz por la que el dominio habla con el exterior

**11. OpenID Connect añade a OAuth 2.0…**

- A) Balanceo de carga
- B) Cifrado de discos
- C) Colas de mensajes
- D) Identidad: saber quién es el usuario

**12. La deuda técnica…**

- A) Son bugs de seguridad únicamente
- B) Es el dinero que se debe al proveedor
- C) Son atajos que habrá que pagar después con trabajo extra
- D) Es el coste de las licencias

**13. Primer paso en una entrevista de diseño de sistemas…**

- A) Aclarar requisitos funcionales y no funcionales
- B) Escribir código
- C) Elegir la base de datos
- D) Dibujar los microservicios

**14. ¿Qué es Zero Trust?**

- A) Desconectar internet
- B) No confiar en ningún proveedor cloud
- C) No usar contraseñas
- D) No confiar por estar dentro de la red: verificar cada petición

**15. Un «bounded context» en DDD es…**

- A) Una transacción de base de datos
- B) El límite de memoria de un servicio
- C) Un límite donde un modelo y sus términos tienen un significado único
- D) Una subred privada

**16. ¿Qué es SOA?**

- A) Un protocolo de red
- B) Un servicio de AWS
- C) Un tipo de base de datos
- D) Arquitectura orientada a servicios, a menudo con un bus central (ESB)

**17. ¿Qué es chaos engineering?**

- A) Provocar fallos controlados para comprobar que el sistema resiste
- B) Programar sin planificación
- C) Un patrón de base de datos
- D) Borrar datos al azar en producción sin control

**18. Un arquitecto empresarial se centra en…**

- A) El conjunto de sistemas de toda la empresa y su alineación con la estrategia
- B) La configuración de un servidor concreto
- C) Programar el frontend
- D) El código de una sola clase

**19. ¿Para qué sirve una landing zone multi-cuenta?**

- A) Aislar entornos y equipos con gobierno, seguridad y costes separados
- B) Evitar usar IAM
- C) Pagar menos impuestos
- D) Tener más regiones

**20. Para «dar el pego» con la jerga, lo importante es…**

- A) Evitar cualquier término técnico
- B) Hablar solo en inglés
- C) Usar el máximo de siglas posible
- D) Usar cada término solo si sabes explicarlo con un ejemplo

**21. ¿Qué significa «pets vs cattle»?**

- A) Bases de datos SQL frente a NoSQL
- B) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables
- C) Producción frente a desarrollo
- D) Costes fijos frente a variables

**22. Una fitness function es…**

- A) Un test automático que comprueba una característica de arquitectura
- B) Una función Lambda de gimnasio
- C) Un indicador de rendimiento del equipo
- D) Una métrica de CPU

**23. ¿Qué es un diagrama ER?**

- A) Uno de entidades y relaciones del modelo de datos
- B) Uno de errores y reintentos
- C) Uno de eventos y respuestas
- D) Uno de entornos y regiones

**24. La estrategia de DR más barata (y con más RTO) es…**

- A) Multi-región activo-activo
- B) Backup & restore
- C) Warm standby
- D) Pilot light

**25. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 403
- B) 404
- C) 500
- D) 401

**26. ¿Qué es un stakeholder?**

- A) El jefe de proyecto únicamente
- B) Un tipo de servidor
- C) Un accionista de la empresa proveedora
- D) Cualquier persona o grupo con interés o influencia en el sistema

**27. En el patrón cache-aside…**

- A) La BD escribe en la caché sola
- B) La caché sustituye a la BD
- C) Nunca se invalida la caché
- D) La app mira la caché; si no está, lee la BD y la guarda en caché

**28. YAGNI significa…**

- A) Repite el código si es más rápido
- B) No construyas lo que todavía no necesitas
- C) Haz todo configurable
- D) Usa siempre el último framework

**29. Para cumplir PCI-DSS con menos esfuerzo se suele…**

- A) Guardar la tarjeta cifrada en la BD de reservas
- B) Pedir la tarjeta por email
- C) Guardar solo el CVV
- D) Tokenizar la tarjeta con el proveedor de pagos y no guardarla

**30. ¿Cuál de estos es un requisito NO funcional?**

- A) El admin puede exportar pedidos a Excel
- B) El cliente recibe un email al registrarse
- C) El usuario puede pagar con tarjeta
- D) El 99 % de las peticiones responde en menos de 300 ms

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Útil con muchos clientes distintos (web, móvil).
2. **C**. Verbo + protocolo. Y si es síncrona o asíncrona.
3. **C**. ~32 $/mes por NAT más el tráfico procesado.
4. **D**. Single Point of Failure. Se elimina con redundancia.
5. **C**. Debezium lee el log de la BD y publica en Kafka.
6. **D**. Rehost, una de las 7 R.
7. **D**. La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.
8. **D**. Una caché sin TTL es un bug esperando.
9. **D**. Un día ≈ 86 400 s. Y para el pico, multiplica.
10. **D**. Los adaptadores (REST, SQL, Kafka) implementan los puertos.
11. **D**. OAuth autoriza; OIDC autentica.
12. **C**. Se registra, se prioriza y se paga poco a poco.
13. **A**. Y acotar el alcance.
14. **D**. Cada llamada se autentica y autoriza.
15. **C**. «Producto» significa cosas distintas en Catálogo y en Almacén.
16. **D**. Precursora de los microservicios, con servicios más grandes y bus central.
17. **A**. Game days, Chaos Monkey, AWS Fault Injection Service.
18. **A**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
19. **A**. Organizations, Control Tower, SCPs.
20. **D**. La jerga sin fondo se detecta en la segunda pregunta.
21. **B**. En la nube, ganado: si falla, se reemplaza.
22. **A**. Ej.: ArchUnit falla si el dominio importa la BD.
23. **A**. Cliente 1—N Pedido: cardinalidades entre entidades.
24. **B**. Orden de coste: backup & restore < pilot light < warm standby < activo-activo.
25. **A**. 401 = no autenticado; 403 = autenticado sin permiso.
26. **D**. Negocio, usuarios, seguridad, operaciones, legal… todos tienen algo que decir.
27. **D**. El patrón de caché más habitual.
28. **B**. You Aren't Gonna Need It: freno a la sobreingeniería.
29. **D**. Si no tocas tarjetas, el alcance de PCI se reduce mucho.
30. **D**. Los no funcionales dicen cómo de bien: rendimiento, disponibilidad, seguridad… y llevan número.

</details>
