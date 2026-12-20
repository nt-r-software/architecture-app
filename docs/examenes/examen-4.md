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

**12. ¿Qué es Zero Trust?**

- A) No usar contraseñas
- B) No confiar en ningún proveedor cloud
- C) No confiar por estar dentro de la red: verificar cada petición
- D) Desconectar internet

**13. Un «bounded context» en DDD es…**

- A) Un límite donde un modelo y sus términos tienen un significado único
- B) Una subred privada
- C) Una transacción de base de datos
- D) El límite de memoria de un servicio

**14. ¿Qué es SOA?**

- A) Un servicio de AWS
- B) Un tipo de base de datos
- C) Un protocolo de red
- D) Arquitectura orientada a servicios, a menudo con un bus central (ESB)

**15. ¿Qué es chaos engineering?**

- A) Borrar datos al azar en producción sin control
- B) Programar sin planificación
- C) Provocar fallos controlados para comprobar que el sistema resiste
- D) Un patrón de base de datos

**16. Un arquitecto empresarial se centra en…**

- A) La configuración de un servidor concreto
- B) Programar el frontend
- C) El código de una sola clase
- D) El conjunto de sistemas de toda la empresa y su alineación con la estrategia

**17. ¿Para qué sirve una landing zone multi-cuenta?**

- A) Aislar entornos y equipos con gobierno, seguridad y costes separados
- B) Pagar menos impuestos
- C) Evitar usar IAM
- D) Tener más regiones

**18. SLO vs SLA…**

- A) SLO es el objetivo interno; SLA el acuerdo con el cliente con penalización
- B) SLA es interno y SLO externo
- C) SLO mide coste y SLA latencia
- D) Son lo mismo

**19. ¿Qué significa «pets vs cattle»?**

- A) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables
- B) Costes fijos frente a variables
- C) Bases de datos SQL frente a NoSQL
- D) Producción frente a desarrollo

**20. ¿Qué es un diagrama ER?**

- A) Uno de entornos y regiones
- B) Uno de eventos y respuestas
- C) Uno de errores y reintentos
- D) Uno de entidades y relaciones del modelo de datos

**21. La estrategia de DR más barata (y con más RTO) es…**

- A) Multi-región activo-activo
- B) Backup & restore
- C) Warm standby
- D) Pilot light

**22. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 403
- B) 401
- C) 404
- D) 500

**23. ¿Qué es un stakeholder?**

- A) Cualquier persona o grupo con interés o influencia en el sistema
- B) Un tipo de servidor
- C) El jefe de proyecto únicamente
- D) Un accionista de la empresa proveedora

**24. En el patrón cache-aside…**

- A) La BD escribe en la caché sola
- B) La app mira la caché; si no está, lee la BD y la guarda en caché
- C) La caché sustituye a la BD
- D) Nunca se invalida la caché

**25. YAGNI significa…**

- A) No construyas lo que todavía no necesitas
- B) Repite el código si es más rápido
- C) Haz todo configurable
- D) Usa siempre el último framework

**26. ¿Cuál de estos es un requisito NO funcional?**

- A) El admin puede exportar pedidos a Excel
- B) El usuario puede pagar con tarjeta
- C) El cliente recibe un email al registrarse
- D) El 99 % de las peticiones responde en menos de 300 ms

**27. Un diagrama de despliegue muestra…**

- A) El orden de las llamadas
- B) Las clases y sus métodos
- C) Las historias de usuario
- D) Dónde se ejecuta cada pieza: red, zonas, servidores, clúster

**28. «Rápido» como requisito es un problema porque…**

- A) Solo aplica a bases de datos
- B) No se puede medir ni comprobar
- C) Lo decide siempre el proveedor cloud
- D) Es demasiado exigente

**29. Ventaja principal de los «diagramas como código» (Mermaid, PlantUML)…**

- A) Son más bonitos
- B) No necesitan leyenda
- C) Los genera la nube automáticamente
- D) Se versionan en git y se revisan junto al código

**30. Autenticación vs autorización…**

- A) Son lo mismo
- B) Contraseña vs usuario
- C) Qué puedes hacer vs quién eres
- D) Quién eres vs qué puedes hacer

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
12. **C**. Cada llamada se autentica y autoriza.
13. **A**. «Producto» significa cosas distintas en Catálogo y en Almacén.
14. **D**. Precursora de los microservicios, con servicios más grandes y bus central.
15. **C**. Game days, Chaos Monkey, AWS Fault Injection Service.
16. **D**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
17. **A**. Organizations, Control Tower, SCPs.
18. **A**. El SLO suele ser más exigente que el SLA.
19. **A**. En la nube, ganado: si falla, se reemplaza.
20. **D**. Cliente 1—N Pedido: cardinalidades entre entidades.
21. **B**. Orden de coste: backup & restore < pilot light < warm standby < activo-activo.
22. **A**. 401 = no autenticado; 403 = autenticado sin permiso.
23. **A**. Negocio, usuarios, seguridad, operaciones, legal… todos tienen algo que decir.
24. **B**. El patrón de caché más habitual.
25. **A**. You Aren't Gonna Need It: freno a la sobreingeniería.
26. **D**. Los no funcionales dicen cómo de bien: rendimiento, disponibilidad, seguridad… y llevan número.
27. **D**. La vista física: VPC, subredes, AZ, balanceador, nodos.
28. **B**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
29. **D**. Si viven con el código, se actualizan en la misma PR.
30. **D**. Primero te identificas; luego se comprueban tus permisos.

</details>
