# Cuestionario · Tema 6. Datos: SQL, NoSQL, CAP y cachés

**1. El teorema CAP dice que, ante una partición de red…**

- A) El sistema siempre se cae
- B) Hay que elegir entre SQL y NoSQL
- C) Se pierden todos los datos
- D) Hay que elegir entre consistencia y disponibilidad

**2. ¿Qué significa la «A» de ACID?**

- A) Disponibilidad
- B) Autenticación
- C) Asincronía
- D) Atomicidad: todo o nada

**3. Consistencia eventual significa…**

- A) Todos verán el mismo dato, pero no necesariamente al instante
- B) Los datos nunca son consistentes
- C) Solo hay consistencia en eventos
- D) Se pierde un dato de vez en cuando

**4. ¿Para qué sirve una réplica de lectura?**

- A) Hacer de caché del navegador
- B) Aceptar más escrituras
- C) Repartir las consultas de lectura y descargar la primaria
- D) Cifrar los datos

**5. Una «partición caliente» es…**

- A) Una tabla en memoria
- B) Un disco que se sobrecalienta
- C) Una partición que recibe mucho más tráfico que las demás
- D) Una partición cifrada

**6. En el patrón cache-aside…**

- A) La caché sustituye a la BD
- B) La BD escribe en la caché sola
- C) Nunca se invalida la caché
- D) La app mira la caché; si no está, lee la BD y la guarda en caché

**7. ¿Por qué toda caché debe tener TTL?**

- A) Para cifrarlos
- B) Porque lo exige el RGPD
- C) Para que ocupe más memoria
- D) Para que los datos caduquen y no se sirvan obsoletos para siempre

**8. En NoSQL (ej. DynamoDB) el modelo se diseña a partir de…**

- A) El tamaño del disco
- B) El diagrama de clases
- C) La normalización a tercera forma normal
- D) Los patrones de acceso (qué consultas se harán)

**9. OLTP frente a OLAP…**

- A) OLAP es para transacciones bancarias
- B) OLTP: operaciones del día a día; OLAP: análisis de grandes volúmenes
- C) OLTP es NoSQL y OLAP es SQL
- D) Son lo mismo

**10. ¿Qué hace el sharding?**

- A) Reparte los datos entre varios servidores según una clave
- B) Borra datos antiguos
- C) Comprime las tablas
- D) Copia la BD entera en otro servidor

**11. ¿Qué es CDC (Change Data Capture)?**

- A) Un tipo de caché
- B) Un control de calidad del código
- C) Una copia de seguridad diaria
- D) Capturar los cambios de una BD y emitirlos como eventos

**12. Un usuario cambia su nombre y al recargar ve el antiguo. Causa probable…**

- A) Falta un índice
- B) Lectura desde una réplica con retraso o caché sin invalidar
- C) El usuario no guardó
- D) La base de datos es NoSQL

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Con red partida: o respondes (A) o respondes bien (C).
2. **D**. Atomicidad, Consistencia, Aislamiento, Durabilidad.
3. **A**. Aceptable para likes; no para saldos.
4. **C**. Ojo con el retraso de replicación.
5. **C**. Elige bien la clave de partición.
6. **D**. El patrón de caché más habitual.
7. **D**. Una caché sin TTL es un bug esperando.
8. **D**. Modelas para las consultas.
9. **B**. No hagas informes pesados sobre la BD de producción.
10. **A**. Escala escrituras horizontalmente.
11. **D**. Debezium lee el log de la BD y publica en Kafka.
12. **B**. Read-your-writes: tras escribir, lee de la primaria.

</details>
