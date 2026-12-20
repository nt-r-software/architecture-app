# Examen tipo carnet nº 4

30 preguntas mezcladas de todos los temas. **30 minutos. Apruebas con 3 fallos como máximo.** Apunta tus respuestas y corrige al final. La versión interactiva genera un examen nuevo cada vez.

**1. Mínimo privilegio significa…**

- A) Dar permisos de admin para no bloquear
- B) Usar un único usuario para todo
- C) Quitar todos los permisos
- D) Dar solo los permisos imprescindibles

**2. ¿Cuál es un value object?**

- A) Cliente con id 123
- B) Un controlador REST
- C) Dinero(10, EUR): sin identidad e inmutable
- D) El repositorio de pedidos

**3. ¿Qué valora más el entrevistador en un live?**

- A) Que uses muchas tecnologías
- B) Que el diagrama quede bonito
- C) Cómo razonas y explicas los trade-offs
- D) Que no hagas preguntas

**4. ¿Para qué sirve una DLQ?**

- A) Borrar mensajes antiguos
- B) Cifrar mensajes
- C) Acelerar la cola principal
- D) Guardar los mensajes que fallan repetidamente para revisarlos

**5. ¿Qué ventaja da GraphQL?**

- A) No necesita servidor
- B) Es siempre más rápido que REST
- C) El cliente pide exactamente los campos que necesita
- D) Sustituye a la base de datos

**6. Según el modelo de responsabilidad compartida, ¿quién parchea el SO de una EC2?**

- A) El fabricante del hardware
- B) Nadie, no hace falta
- C) AWS
- D) Tú (el cliente)

**7. ¿Qué es arc42?**

- A) Un patrón de microservicios
- B) Un servicio de AWS
- C) Un lenguaje de programación
- D) Una plantilla de documentación de arquitectura con 12 secciones

**8. ¿Qué hace CQRS?**

- A) Cifra las consultas
- B) Replica la base de datos
- C) Comprime los mensajes
- D) Separa el modelo de escritura del de lectura

**9. De más control a menos gestión, el orden es…**

- A) Lambda → EC2 → contenedores
- B) Todos dan el mismo control
- C) Contenedores → Lambda → EC2
- D) EC2 → contenedores (ECS/EKS) → Lambda

**10. ¿Qué es un stakeholder?**

- A) Un accionista de la empresa proveedora
- B) El jefe de proyecto únicamente
- C) Un tipo de servidor
- D) Cualquier persona o grupo con interés o influencia en el sistema

**11. En el patrón cache-aside…**

- A) Nunca se invalida la caché
- B) La BD escribe en la caché sola
- C) La caché sustituye a la BD
- D) La app mira la caché; si no está, lee la BD y la guarda en caché

**12. YAGNI significa…**

- A) Repite el código si es más rápido
- B) Usa siempre el último framework
- C) No construyas lo que todavía no necesitas
- D) Haz todo configurable

**13. Coste silencioso típico en AWS que conviene vigilar…**

- A) NAT Gateway y transferencia de datos
- B) Los security groups
- C) Las etiquetas
- D) Los usuarios de IAM

**14. ¿Cuál de estos es un requisito NO funcional?**

- A) El cliente recibe un email al registrarse
- B) El usuario puede pagar con tarjeta
- C) El admin puede exportar pedidos a Excel
- D) El 99 % de las peticiones responde en menos de 300 ms

**15. Un diagrama de despliegue muestra…**

- A) Las clases y sus métodos
- B) El orden de las llamadas
- C) Dónde se ejecuta cada pieza: red, zonas, servidores, clúster
- D) Las historias de usuario

**16. ¿Qué significa «pets vs cattle»?**

- A) Producción frente a desarrollo
- B) Costes fijos frente a variables
- C) Bases de datos SQL frente a NoSQL
- D) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables

**17. «Rápido» como requisito es un problema porque…**

- A) No se puede medir ni comprobar
- B) Es demasiado exigente
- C) Lo decide siempre el proveedor cloud
- D) Solo aplica a bases de datos

**18. Ventaja principal de los «diagramas como código» (Mermaid, PlantUML)…**

- A) Se versionan en git y se revisan junto al código
- B) No necesitan leyenda
- C) Los genera la nube automáticamente
- D) Son más bonitos

**19. ¿Qué es un diagrama ER?**

- A) Uno de entidades y relaciones del modelo de datos
- B) Uno de entornos y regiones
- C) Uno de errores y reintentos
- D) Uno de eventos y respuestas

**20. En C4, un «contenedor» es…**

- A) Un bucket de S3 únicamente
- B) Una clase Java
- C) Siempre un contenedor Docker
- D) Cualquier cosa desplegable: una app, una BD, una función

**21. ¿Cómo cierras un live de HLD?**

- A) «Pues eso es todo»
- B) Resumen: problema, solución, decisiones clave, riesgos y fase 2
- C) Borrando la pizarra
- D) Pidiendo el resultado

**22. ¿Por qué toda caché debe tener TTL?**

- A) Para que los datos caduquen y no se sirvan obsoletos para siempre
- B) Para que ocupe más memoria
- C) Porque lo exige el RGPD
- D) Para cifrarlos

**23. Principal inconveniente de serverless (Lambda)…**

- A) Arranques en frío, límites y dependencia del proveedor
- B) Tienes que parchear el sistema operativo
- C) Pagas aunque no se use
- D) No escala

**24. ¿Qué hace un API Gateway?**

- A) Guarda los datos de la API
- B) Punto de entrada: autenticación, rate limiting y enrutado
- C) Compila el código
- D) Hace backups

**25. En un HLD, ¿qué NO hace falta?**

- A) El detalle de cada clase y método
- B) Los sistemas externos
- C) Los riesgos
- D) Los requisitos no funcionales

**26. Look-to-book de 1000:1 significa que…**

- A) Hay 1000 hoteles
- B) Hay 1000 reservas por búsqueda
- C) La web tarda 1000 ms
- D) Hay 1000 búsquedas por cada reserva: necesitas caché

**27. Si te falta un dato (por ejemplo, el volumen), lo mejor es…**

- A) Parar hasta que te lo den
- B) Ignorarlo
- C) Inventarlo sin decirlo
- D) Hacer un supuesto explícito y seguir

**28. Kafka se diferencia de una cola clásica en que…**

- A) Solo admite un consumidor
- B) Es un log: los mensajes se conservan y se pueden releer
- C) No ordena los mensajes
- D) Borra el mensaje al leerlo

**29. ¿Para qué se hacen estimaciones (back-of-the-envelope)?**

- A) Para calcular el sueldo
- B) Para impresionar con matemáticas
- C) No sirven para nada
- D) Para dimensionar: peticiones/s, almacenamiento, ancho de banda

**30. Consistencia eventual significa…**

- A) Solo hay consistencia en eventos
- B) Se pierde un dato de vez en cuando
- C) Los datos nunca son consistentes
- D) Todos verán el mismo dato, pero no necesariamente al instante

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Reduce el daño si una credencial se filtra.
2. **C**. Dos Dinero(10, EUR) son iguales; dos clientes con el mismo nombre no.
3. **C**. Por eso hay que pensar en voz alta.
4. **D**. Evita que un mensaje veneno bloquee la cola. Ponle alarma.
5. **C**. Útil con muchos clientes distintos (web, móvil).
6. **D**. AWS asegura la nube; tú lo que pones en ella.
7. **D**. Contexto, restricciones, estrategia, vistas, decisiones, riesgos, glosario…
8. **D**. Command Query Responsibility Segregation.
9. **D**. Más gestionado = menos trabajo operativo y menos control.
10. **D**. Negocio, usuarios, seguridad, operaciones, legal… todos tienen algo que decir.
11. **D**. El patrón de caché más habitual.
12. **C**. You Aren't Gonna Need It: freno a la sobreingeniería.
13. **A**. ~32 $/mes por NAT más el tráfico procesado.
14. **D**. Los no funcionales dicen cómo de bien: rendimiento, disponibilidad, seguridad… y llevan número.
15. **C**. La vista física: VPC, subredes, AZ, balanceador, nodos.
16. **D**. En la nube, ganado: si falla, se reemplaza.
17. **A**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
18. **A**. Si viven con el código, se actualizan en la misma PR.
19. **A**. Cliente 1—N Pedido: cardinalidades entre entidades.
20. **D**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
21. **B**. Cierre en 4 frases y preguntas al entrevistador.
22. **A**. Una caché sin TTL es un bug esperando.
23. **A**. A cambio: cero servidores que gestionar y pago por uso.
24. **B**. Kong, Amazon API Gateway, Apigee…
25. **A**. Eso es LLD.
26. **D**. Las búsquedas no deben ir contra el CRS directamente.
27. **D**. «Voy a asumir X; si cambia, ajusto esta parte».
28. **B**. Retención configurable y varios grupos de consumidores.
29. **D**. Los números guían decisiones: ¿hace falta sharding?, ¿caché?
30. **D**. Aceptable para likes; no para saldos.

</details>
