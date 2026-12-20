# Examen tipo carnet nº 3

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. ¿Qué haces en los primeros minutos de un live de HLD?**

- A) Dibujar microservicios directamente
- B) Escribir código
- C) Elegir el lenguaje de programación
- D) Preguntas aclaratorias y apuntar supuestos

**2. Coste silencioso típico en AWS que conviene vigilar…**

- A) NAT Gateway y transferencia de datos
- B) Los security groups
- C) Los usuarios de IAM
- D) Las etiquetas

**3. Un «breaking change» en una API es…**

- A) Un parche de seguridad
- B) Un cambio en los logs
- C) Una mejora de rendimiento
- D) Un cambio que rompe a los clientes existentes

**4. ¿Para qué sirve un channel manager?**

- A) Calcular las nóminas
- B) Repartir ARI a las OTAs y recibir sus reservas
- C) Gestionar el check-in
- D) Cobrar con tarjeta

**5. En un acortador de URLs, ¿qué domina normalmente?**

- A) Las subidas de vídeo
- B) Las lecturas (redirecciones) sobre las escrituras
- C) Las escrituras sobre las lecturas
- D) Los pagos

**6. ¿Qué sistema tiene el inventario y las reservas de TODA la cadena?**

- A) CRS
- B) PMS
- C) GDS
- D) CRM

**7. Una fitness function es…**

- A) Una función Lambda de gimnasio
- B) Una métrica de CPU
- C) Un test automático que comprueba una característica de arquitectura
- D) Un indicador de rendimiento del equipo

**8. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) Se puede deshacer barato, así que se decide rápido
- B) La toman dos personas
- C) Necesita dos ADRs
- D) Afecta a dos sistemas

**9. ¿Cuál NO es un pilar de Well-Architected?**

- A) Portabilidad
- B) Optimización de costes
- C) Fiabilidad
- D) Sostenibilidad

**10. ¿Qué es un stakeholder?**

- A) Un accionista de la empresa proveedora
- B) Un tipo de servidor
- C) El jefe de proyecto únicamente
- D) Cualquier persona o grupo con interés o influencia en el sistema

**11. ¿Qué significa la «A» de ACID?**

- A) Disponibilidad
- B) Atomicidad: todo o nada
- C) Autenticación
- D) Asincronía

**12. En el patrón cache-aside…**

- A) Nunca se invalida la caché
- B) La caché sustituye a la BD
- C) La BD escribe en la caché sola
- D) La app mira la caché; si no está, lee la BD y la guarda en caché

**13. En Black Friday el envío de emails (síncrono) tumba el checkout. Solución…**

- A) Quitar los emails
- B) Escalar verticalmente el servidor de email
- C) Pasar el envío de emails a una cola asíncrona
- D) Aumentar el timeout a 60 s

**14. El estándar XML del sector para mensajes de reservas es…**

- A) AsyncAPI
- B) UML
- C) OpenTravel (mensajes OTA_…)
- D) GraphQL

**15. En C4, un «contenedor» es…**

- A) Una clase Java
- B) Cualquier cosa desplegable: una app, una BD, una función
- C) Un bucket de S3 únicamente
- D) Siempre un contenedor Docker

**16. Te preguntan por una tecnología que no conoces. ¿Qué haces?**

- A) Dices que no hace falta
- B) Lo reconoces y razonas desde el problema que resolverías
- C) Cambias de tema
- D) Te lo inventas

**17. El patrón Strangler Fig sirve para…**

- A) Hacer pruebas de carga
- B) Migrar un legado poco a poco detrás de una fachada
- C) Cifrar datos
- D) Escalar bases de datos

**18. Te preguntan algo que no sabes. Lo mejor es…**

- A) Quedarte en silencio
- B) Inventarte una respuesta segura
- C) Cambiar de tema
- D) Decirlo y razonar en voz alta desde principios

**19. ¿Qué es SOA?**

- A) Un tipo de base de datos
- B) Arquitectura orientada a servicios, a menudo con un bus central (ESB)
- C) Un protocolo de red
- D) Un servicio de AWS

**20. ¿Para qué se añade jitter a los reintentos?**

- A) Para ahorrar memoria
- B) Para cifrar las peticiones
- C) Para que los reintentos sean más rápidos
- D) Para que los clientes no reintenten todos a la vez

**21. Para «dar el pego» con la jerga, lo importante es…**

- A) Hablar solo en inglés
- B) Usar el máximo de siglas posible
- C) Usar cada término solo si sabes explicarlo con un ejemplo
- D) Evitar cualquier término técnico

**22. RevPAR es…**

- A) El precio máximo de una habitación
- B) El número de reservas por día
- C) Un sistema de reservas
- D) Ingresos por habitación disponible (ocupación × ADR)

**23. ¿Qué significa «pets vs cattle»?**

- A) Costes fijos frente a variables
- B) Bases de datos SQL frente a NoSQL
- C) Producción frente a desarrollo
- D) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables

**24. ¿Cómo cierras un live de HLD?**

- A) Pidiendo el resultado
- B) «Pues eso es todo»
- C) Resumen: problema, solución, decisiones clave, riesgos y fase 2
- D) Borrando la pizarra

**25. «Lift-and-shift» es…**

- A) Migrar a la nube tal cual, sin rediseñar
- B) Comprar un SaaS
- C) Eliminar la aplicación
- D) Rediseñar todo como microservicios

**26. Según la ley de Conway…**

- A) Cada 18 meses se duplica la potencia de cómputo
- B) Todo sistema tiende al desorden
- C) Añadir gente a un proyecto retrasado lo retrasa más
- D) Los sistemas reflejan la estructura de comunicación de la organización

**27. Degradación elegante significa…**

- A) Quitar funcionalidades cada versión
- B) Seguir dando lo principal aunque falle algo secundario
- C) Bajar la calidad de las imágenes siempre
- D) Que el sistema se apague poco a poco

**28. ¿Qué es una capa anticorrupción (ACL)?**

- A) Un firewall de aplicaciones
- B) Un antivirus
- C) Un traductor que protege tu modelo del modelo de otro sistema
- D) Una lista de control de acceso de red

**29. Según el modelo de responsabilidad compartida, ¿quién parchea el SO de una EC2?**

- A) AWS
- B) El fabricante del hardware
- C) Nadie, no hace falta
- D) Tú (el cliente)

**30. ¿Qué hace el sharding?**

- A) Reparte los datos entre varios servidores según una clave
- B) Borra datos antiguos
- C) Copia la BD entera en otro servidor
- D) Comprime las tablas

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Diseñar sin entender el problema es el error número uno.
2. **A**. ~32 $/mes por NAT más el tráfico procesado.
3. **D**. Quitar o renombrar un campo. Requiere nueva versión.
4. **B**. Una sola integración en vez de una por OTA.
5. **B**. Ratio lectura/escritura alto → caché y réplicas.
6. **A**. El PMS es de cada hotel; el CRS es central.
7. **C**. Ej.: ArchUnit falla si el dominio importa la BD.
8. **A**. Las irreversibles merecen análisis; las reversibles, velocidad.
9. **A**. La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.
10. **D**. Negocio, usuarios, seguridad, operaciones, legal… todos tienen algo que decir.
11. **B**. Atomicidad, Consistencia, Aislamiento, Durabilidad.
12. **D**. El patrón de caché más habitual.
13. **C**. Lo no crítico, asíncrono: el checkout no debe depender del email.
14. **C**. OTA_HotelAvailRQ, OTA_HotelResNotifRQ…
15. **B**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
16. **B**. La honestidad con razonamiento puntúa; inventar se detecta.
17. **B**. Nunca el big bang rewrite.
18. **D**. Inventar se nota; razonar puntúa.
19. **B**. Precursora de los microservicios, con servicios más grandes y bus central.
20. **D**. Evita la estampida (thundering herd).
21. **C**. La jerga sin fondo se detecta en la segunda pregunta.
22. **D**. Métrica clave del revenue management.
23. **D**. En la nube, ganado: si falla, se reemplaza.
24. **C**. Cierre en 4 frases y preguntas al entrevistador.
25. **A**. Rehost, una de las 7 R.
26. **D**. Tres equipos tienden a producir tres componentes. Por eso arquitectura y organización van juntas.
27. **B**. Sin recomendaciones, la tienda sigue vendiendo.
28. **C**. Típica al integrarse con legados.
29. **D**. AWS asegura la nube; tú lo que pones en ella.
30. **A**. Escala escrituras horizontalmente.

</details>
