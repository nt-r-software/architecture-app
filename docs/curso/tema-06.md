# Tema 6. Datos: SQL, NoSQL, CAP y cachés

**Prioridad:** Crítico · **Tiempo:** 1 h 30

> Los datos sobreviven a las aplicaciones. Elige el almacén según cómo se LEEN y ESCRIBEN los datos, y decide conscientemente cuánta consistencia necesitas.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. Relacional (SQL)"]
  P1["2. NoSQL"]
  P2["3. ACID vs BASE"]
  P3["4. Teorema CAP"]
  P4["5. Réplicas"]
  P5["6. Particionado (sharding)"]
  P6["7. Caché"]
  P7["8. Analítica"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **Relacional (SQL).** Tablas, relaciones, JOINs y transacciones ACID. PostgreSQL, MySQL, Aurora. La opción por defecto cuando dudas.
2. **NoSQL.** Documentales (MongoDB, DynamoDB), clave-valor (Redis), columnares anchas (Cassandra), grafos (Neo4j). Escalan horizontalmente pero exigen pensar en los patrones de acceso desde el principio.
3. **ACID vs BASE.** ACID: atomicidad, consistencia, aislamiento, durabilidad. BASE: disponible, estado blando, consistencia eventual. Fiabilidad estricta frente a escala y disponibilidad.
4. **Teorema CAP.** Ante una partición de red, un sistema distribuido elige entre Consistencia (todos ven lo mismo) y Disponibilidad (siempre responde). PACELC añade: sin partición, latencia vs consistencia.
5. **Réplicas.** Copias de la base de datos. Réplicas de lectura para repartir consultas; réplica en otra AZ para alta disponibilidad. Retraso de replicación = lecturas algo antiguas.
6. **Particionado (sharding).** Partir los datos entre varias máquinas por una clave (cliente, región). Escala escrituras; elegir mal la clave crea particiones calientes.
7. **Caché.** Guardar en memoria (Redis, CDN) lo que se lee mucho. Cache-aside, write-through, TTL. Lo difícil: invalidar.
8. **Analítica.** OLTP (operaciones del día a día) vs OLAP (análisis). Data warehouse (Redshift, BigQuery, Snowflake), data lake (S3), lakehouse, ETL/ELT y CDC para mover datos.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ SQL vs NoSQL con ejemplos<br>☐ Qué es una transacción<br>☐ Qué es una caché |
| **Junior** | ☐ ACID y BASE<br>☐ Explicar CAP sin equivocarse<br>☐ Índices y por qué aceleran las consultas |
| **Senior** | ☐ Elegir almacén según patrones de acceso<br>☐ Réplicas, sharding y particiones calientes<br>☐ Estrategias de caché e invalidación |
| **Experto** | ☐ Persistencia políglota con consistencia eventual controlada<br>☐ Diseño single-table en DynamoDB<br>☐ Arquitecturas de datos: data mesh, lakehouse, CDC |

## Esquema: Modelar para las consultas: DynamoDB single-table

`Tabla «tienda» (DynamoDB)`

```text
PK              | SK                 | atributos
----------------+--------------------+-------------------------
CLIENTE#123     | PERFIL             | nombre=Ana, email=…
CLIENTE#123     | PEDIDO#2026-12-01  | total=49,90, estado=PAGADO
CLIENTE#123     | PEDIDO#2026-12-18  | total=12,00, estado=ENVIADO
PRODUCTO#88     | INFO               | nombre=Taza, precio=9,90

Consulta: «pedidos de un cliente, más recientes primero»
  Query PK = CLIENTE#123 AND begins_with(SK, 'PEDIDO#')
```

1. **Clave de partición** (Partition key): Reparte los datos entre servidores. Debe tener muchos valores distintos.
2. **Clave de ordenación** (Sort key): Ordena dentro de la partición y permite rangos (fechas).
3. **Varias entidades, una tabla** (Single-table design): Perfil y pedidos juntos para leerlos en una sola consulta.
4. **Patrón de acceso** (Access pattern): Se diseña al revés que en SQL: primero las consultas.

## Casos: ¿qué harías?

<details><summary><b>La base de datos va al 95 % de CPU con consultas de lectura</b></summary>

1. Consultas lentas e índices (EXPLAIN)
2. Caché para lo más leído
3. Réplicas de lectura

**Clave:** Lecturas sin índice o sin caché.

</details>

<details><summary><b>Un usuario cambia su nombre y al recargar ve el antiguo</b></summary>

1. ¿Lee de una réplica con retraso?
2. ¿Caché sin invalidar?
3. Read-your-writes: leer de primaria tras escribir

**Clave:** Consistencia eventual mal gestionada.

</details>

<details><summary><b>Una tabla DynamoDB devuelve throttling solo con un cliente grande</b></summary>

1. Clave de partición
2. Distribución del tráfico por clave
3. Write sharding (añadir sufijo a la clave)

**Clave:** Partición caliente.

</details>

<details><summary><b>Negocio quiere informes pesados sobre la base de datos de producción</b></summary>

1. Separar OLTP y OLAP
2. Réplica o CDC a un data warehouse
3. ETL nocturno

**Clave:** Mezclar analítica con operación degrada el servicio.

</details>

## Así suena un arquitecto

- **«¿Cuáles son los patrones de acceso?»**  
  Qué consultas se harán y con qué frecuencia. Decide el modelo, sobre todo en NoSQL.
- **«Aquí nos vale consistencia eventual»**  
  Se acepta que durante unos segundos no todos vean el último dato (ej.: likes).
- **«Eso es una partición caliente»**  
  Hot partition: una clave recibe casi todo el tráfico y satura un nodo.
- **«Hay dos problemas difíciles: invalidar cachés y poner nombres»**  
  Chiste clásico (Phil Karlton). Lo dirás y la gente sonreirá.
- **«Lectura desde réplica, escritura en primaria»**  
  Separar lecturas y escrituras para escalar la base de datos.
- **«Source of truth»**  
  Qué sistema tiene el dato bueno. El resto son copias o cachés.

## Trucos

- Si dudas, PostgreSQL.
- CAP: con red rota, o respondes (A) o respondes bien (C). Las dos, no.
- Una caché sin TTL es un bug que aún no ha ocurrido.
- En NoSQL modelas para las consultas; en SQL modelas los datos y luego consultas.
- RPO pregunta cuántos datos puedes perder; las réplicas y los backups son la respuesta.

## Práctica

- [ ] Diseña el modelo ER de la tienda (clientes, pedidos, líneas, productos) y luego la versión DynamoDB single-table.
- [ ] En el lab (localstack) hay DynamoDB: ¿cuál es la clave de partición? ¿Sería caliente?
- [ ] Escribe la estrategia de caché para el catálogo de productos (qué, dónde, TTL, invalidación).

## Para ampliar

- <https://martin.kleppmann.com/>
- <https://aws.amazon.com/nosql/>

## Cuestionario

[Cuestionario del tema 6](../cuestionarios/tema-06.md)

**Siguiente:** [Tema 7. Escalabilidad, rendimiento y resiliencia](tema-07.md)
