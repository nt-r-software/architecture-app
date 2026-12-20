# Examen tipo carnet nº 5

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. Para cumplir PCI-DSS con menos esfuerzo se suele…**

- A) Guardar la tarjeta cifrada en la BD de reservas
- B) Pedir la tarjeta por email
- C) Tokenizar la tarjeta con el proveedor de pagos y no guardarla
- D) Guardar solo el CVV

**2. ¿Para qué sirve una traza distribuida?**

- A) Cifrar el tráfico
- B) Hacer backups
- C) Seguir una petición a través de todos los servicios
- D) Contar usuarios

**3. SLO vs SLA…**

- A) Son lo mismo
- B) SLA es interno y SLO externo
- C) SLO es el objetivo interno; SLA el acuerdo con el cliente con penalización
- D) SLO mide coste y SLA latencia

**4. RPO significa…**

- A) Cuántos datos (en tiempo) puedes permitirte perder
- B) Peticiones por segundo
- C) Cuánto tardas en recuperarte
- D) Coste por hora

**5. ¿Qué significa «pets vs cattle»?**

- A) Producción frente a desarrollo
- B) Costes fijos frente a variables
- C) Bases de datos SQL frente a NoSQL
- D) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables

**6. Una arquitectura orientada a eventos da sobre todo…**

- A) Menos componentes
- B) Consistencia fuerte inmediata
- C) Depuración más sencilla
- D) Desacoplamiento entre productores y consumidores

**7. Para migrar el PMS de cientos de hoteles conviene…**

- A) Mantener los dos para siempre sin sincronizar
- B) Oleadas hotel a hotel con una capa anticorrupción (Strangler Fig)
- C) Reescribirlo desde cero sin legado
- D) Cambiarlo todo el mismo día en agosto

**8. DRY trata sobre…**

- A) No usar bases de datos
- B) No escribir comentarios
- C) Desplegar sin pruebas
- D) No duplicar conocimiento o reglas de negocio

**9. Degradación elegante significa…**

- A) Bajar la calidad de las imágenes siempre
- B) Seguir dando lo principal aunque falle algo secundario
- C) Quitar funcionalidades cada versión
- D) Que el sistema se apague poco a poco

**10. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 500
- B) 404
- C) 401
- D) 403

**11. Una fitness function es…**

- A) Un indicador de rendimiento del equipo
- B) Una métrica de CPU
- C) Una función Lambda de gimnasio
- D) Un test automático que comprueba una característica de arquitectura

**12. Un «bounded context» en DDD es…**

- A) Un límite donde un modelo y sus términos tienen un significado único
- B) El límite de memoria de un servicio
- C) Una transacción de base de datos
- D) Una subred privada

**13. Si te falta un dato (por ejemplo, el volumen), lo mejor es…**

- A) Inventarlo sin decirlo
- B) Hacer un supuesto explícito y seguir
- C) Parar hasta que te lo den
- D) Ignorarlo

**14. Según la ley de Conway…**

- A) Añadir gente a un proyecto retrasado lo retrasa más
- B) Cada 18 meses se duplica la potencia de cómputo
- C) Los sistemas reflejan la estructura de comunicación de la organización
- D) Todo sistema tiende al desorden

**15. ¿Cuántos pilares tiene AWS Well-Architected?**

- A) 4
- B) 6
- C) 5
- D) 10

**16. ¿Cuál NO es un pilar de Well-Architected?**

- A) Sostenibilidad
- B) Fiabilidad
- C) Portabilidad
- D) Optimización de costes

**17. ¿Para qué se añade jitter a los reintentos?**

- A) Para ahorrar memoria
- B) Para cifrar las peticiones
- C) Para que los clientes no reintenten todos a la vez
- D) Para que los reintentos sean más rápidos

**18. Los tres pilares de la observabilidad son…**

- A) Dev, pre y pro
- B) Métricas, logs y trazas
- C) Alertas, dashboards y emails
- D) CPU, RAM y disco

**19. Ante «diseña una app como Uber», lo PRIMERO es…**

- A) Decir que se hará en Kubernetes
- B) Elegir la base de datos
- C) Preguntar requisitos: usuarios, volumen, qué es crítico
- D) Dibujar los microservicios

**20. ¿Qué hace CQRS?**

- A) Separa el modelo de escritura del de lectura
- B) Cifra las consultas
- C) Comprime los mensajes
- D) Replica la base de datos

**21. OpenID Connect añade a OAuth 2.0…**

- A) Identidad: saber quién es el usuario
- B) Cifrado de discos
- C) Balanceo de carga
- D) Colas de mensajes

**22. Un arquitecto empresarial se centra en…**

- A) El código de una sola clase
- B) Programar el frontend
- C) La configuración de un servidor concreto
- D) El conjunto de sistemas de toda la empresa y su alineación con la estrategia

**23. ¿Qué es SOA?**

- A) Un protocolo de red
- B) Arquitectura orientada a servicios, a menudo con un bus central (ESB)
- C) Un servicio de AWS
- D) Un tipo de base de datos

**24. ¿Para qué sirve una réplica de lectura?**

- A) Cifrar los datos
- B) Hacer de caché del navegador
- C) Aceptar más escrituras
- D) Repartir las consultas de lectura y descargar la primaria

**25. Para explicar el orden de llamadas de un login con SSO, usas…**

- A) Un diagrama de despliegue
- B) Un diagrama de contexto
- C) Un diagrama ER
- D) Un diagrama de secuencia

**26. Proponen DDD + CQRS + event sourcing para un CRUD de 3 tablas. Es…**

- A) Obligatorio en la nube
- B) Sobreingeniería: la complejidad no se corresponde con el problema
- C) Lo mínimo recomendable
- D) La única forma correcta

**27. ¿Qué es una capa anticorrupción (ACL)?**

- A) Un traductor que protege tu modelo del modelo de otro sistema
- B) Un firewall de aplicaciones
- C) Un antivirus
- D) Una lista de control de acceso de red

**28. En C4, un «contenedor» es…**

- A) Un bucket de S3 únicamente
- B) Cualquier cosa desplegable: una app, una BD, una función
- C) Una clase Java
- D) Siempre un contenedor Docker

**29. El patrón Strangler Fig sirve para…**

- A) Hacer pruebas de carga
- B) Migrar un legado poco a poco detrás de una fachada
- C) Escalar bases de datos
- D) Cifrar datos

**30. ¿Qué es chaos engineering?**

- A) Programar sin planificación
- B) Provocar fallos controlados para comprobar que el sistema resiste
- C) Borrar datos al azar en producción sin control
- D) Un patrón de base de datos

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **C**. Si no tocas tarjetas, el alcance de PCI se reduce mucho.
2. **C**. Con un trace ID propagado de servicio en servicio.
3. **C**. El SLO suele ser más exigente que el SLA.
4. **A**. RTO es el tiempo de recuperación.
5. **D**. En la nube, ganado: si falla, se reemplaza.
6. **D**. A cambio, más difícil de seguir: hace falta buena observabilidad.
7. **B**. Incremental y fuera de temporada alta.
8. **D**. La regla del IVA vive en un sitio. Duplicar código parecido a veces está bien.
9. **B**. Sin recomendaciones, la tienda sigue vendiendo.
10. **D**. 401 = no autenticado; 403 = autenticado sin permiso.
11. **D**. Ej.: ArchUnit falla si el dominio importa la BD.
12. **A**. «Producto» significa cosas distintas en Catálogo y en Almacén.
13. **B**. «Voy a asumir X; si cambia, ajusto esta parte».
14. **C**. Tres equipos tienden a producir tres componentes. Por eso arquitectura y organización van juntas.
15. **B**. Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, costes y sostenibilidad.
16. **C**. La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.
17. **C**. Evita la estampida (thundering herd).
18. **B**. OpenTelemetry cubre los tres.
19. **C**. Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.
20. **A**. Command Query Responsibility Segregation.
21. **A**. OAuth autoriza; OIDC autentica.
22. **D**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
23. **B**. Precursora de los microservicios, con servicios más grandes y bus central.
24. **D**. Ojo con el retraso de replicación.
25. **D**. Lo que pasa en el tiempo se cuenta con secuencia.
26. **B**. Complejidad accidental. KISS y YAGNI.
27. **A**. Típica al integrarse con legados.
28. **B**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
29. **B**. Nunca el big bang rewrite.
30. **B**. Game days, Chaos Monkey, AWS Fault Injection Service.

</details>
