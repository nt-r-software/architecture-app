# Tema 4. Estilos arquitectónicos: del monolito a los microservicios

**Prioridad:** Crítico · **Tiempo:** 1 h 30

> No hay estilo mejor, hay estilos que encajan con tu problema y tu equipo. Empieza por un monolito modular bien hecho y separa servicios cuando tengas un motivo medible.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. Monolito"]
  P1["2. Monolito modular"]
  P2["3. SOA"]
  P3["4. Microservicios"]
  P4["5. Event-driven (orientada a eventos)"]
  P5["6. Serverless"]
  P6["7. CQRS y Event Sourcing"]
  P7["8. Migrar: Strangler Fig"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **Monolito.** Una sola aplicación desplegable. Simple de desarrollar, probar y desplegar. El problema llega cuando crece sin orden: «big ball of mud».
2. **Monolito modular.** Un único despliegue, pero dividido en módulos con fronteras claras (por bounded context). Lo mejor de los dos mundos para la mayoría de empresas.
3. **SOA.** Arquitectura orientada a servicios clásica: servicios grandes de empresa conectados por un ESB (bus) central. Precursora de los microservicios.
4. **Microservicios.** Servicios pequeños, desplegables por separado, cada uno con SU base de datos y SU equipo. Escalan y evolucionan por separado, a cambio de red, consistencia eventual y operación compleja.
5. **Event-driven (orientada a eventos).** Los servicios publican eventos («PedidoCreado») y otros reaccionan. Desacoplamiento máximo; más difícil de seguir y depurar.
6. **Serverless.** Funciones (Lambda) y servicios gestionados: no gestionas servidores, pagas por uso y escala solo. Ojo a arranques en frío, límites y vendor lock-in.
7. **CQRS y Event Sourcing.** CQRS separa el modelo de escritura y el de lectura. Event Sourcing guarda la lista de eventos en vez del estado final. Potentes, pero solo donde hacen falta.
8. **Migrar: Strangler Fig.** Para salir de un legado: pones una fachada delante y vas sustituyendo funcionalidades una a una hasta que el viejo sistema se puede apagar. Nunca el «big bang rewrite».

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Diferenciar monolito y microservicios<br>☐ Saber qué es serverless<br>☐ Qué es una arquitectura orientada a eventos |
| **Junior** | ☐ Ventajas e inconvenientes de cada estilo<br>☐ Base de datos por servicio y por qué<br>☐ Explicar el patrón Strangler Fig |
| **Senior** | ☐ Decidir cuándo partir un monolito (y cuándo no)<br>☐ Evitar el monolito distribuido<br>☐ Coreografía vs orquestación |
| **Experto** | ☐ Diseñar plataformas event-driven con contratos de eventos<br>☐ CQRS/Event Sourcing con proyecciones y reconstrucción<br>☐ Topologías de equipos (Team Topologies) alineadas con la arquitectura |

## Esquema: Monolito modular vs microservicios

`Pizarra · comparación`

```text
MONOLITO MODULAR                 MICROSERVICIOS
+------------------------+       [Catálogo]  [Pedidos]  [Pagos]
| Catálogo | Pedidos     |          |          |         |
|----------+-------------|        (BD)       (BD)      (BD)
| Pagos    | Envíos      |          \________|_________/
+------------------------+               bus de eventos
      1 despliegue                   N despliegues
      1 base de datos                N bases de datos
      llamadas en memoria            llamadas por red
```

1. **Módulos con fronteras** (Modules): Partido por dominios, pero en un único proceso.
2. **Servicios independientes** (Services): Cada uno su despliegue y su equipo.
3. **Datos** (Data ownership): Monolito: una BD (con esquemas por módulo). Microservicios: una por servicio.
4. **Comunicación** (Communication): En memoria es rápida y fiable; por red hay latencia y fallos.
5. **Despliegue** (Deployment): Uno frente a muchos: más independencia, más operación.

## Casos: ¿qué harías?

<details><summary><b>Una startup de 4 devs quiere empezar con 15 microservicios</b></summary>

1. Tamaño del equipo vs número de servicios
2. Coste de operar (CI/CD, observabilidad, red)
3. Proponer monolito modular con fronteras claras

**Clave:** Microservicios resuelven problemas de organización y escala que aún no tienen.

</details>

<details><summary><b>Para desplegar el servicio de Pedidos hay que desplegar también Pagos y Stock</b></summary>

1. ¿Comparten base de datos o librería de modelos?
2. ¿Llamadas síncronas en cadena?
3. Contratos versionados y eventos

**Clave:** Monolito distribuido: acoplamiento de despliegue.

</details>

<details><summary><b>Hay que modernizar un sistema de 15 años en COBOL/Java antiguo</b></summary>

1. Fachada/API delante del legado
2. Identificar una funcionalidad acotada para sacarla primero
3. Capa anticorrupción y medir

**Clave:** Strangler Fig: migración incremental, sin big bang.

</details>

<details><summary><b>Una Lambda tarda 3 s la primera vez</b></summary>

1. Cold start: tamaño del paquete y runtime
2. Provisioned concurrency o SnapStart
3. ¿Es un caso para contenedor siempre encendido?

**Clave:** Arranque en frío, el peaje de serverless.

</details>

## Así suena un arquitecto

- **«Monolith first»**  
  Empieza con un monolito y extrae servicios cuando conozcas bien el dominio (Martin Fowler).
- **«Eso es un monolito distribuido»**  
  Microservicios que se despliegan juntos y se llaman en cadena: lo peor de ambos mundos.
- **«Cada servicio es dueño de sus datos»**  
  Database per service: nadie lee la tabla de otro servicio; se pide por API o evento.
- **«Apliquemos un strangler»**  
  Migrar el legado poco a poco detrás de una fachada en vez de reescribirlo todo de golpe.
- **«¿Coreografía u orquestación?»**  
  Cada servicio reacciona a eventos (coreografía) o uno central dirige el proceso (orquestación).
- **«Blast radius»**  
  Radio de la explosión: a cuántas cosas afecta un fallo. Partir en servicios lo reduce.

## Trucos

- Microservicios son una solución a un problema de organización tanto como técnico.
- Si dos servicios siempre se despliegan juntos, son un servicio.
- Serverless no significa sin servidores: significa que no son tu problema.
- Event sourcing: como el extracto del banco; el saldo se calcula sumando movimientos.
- La primera regla de los sistemas distribuidos: no distribuyas si no hace falta.

## Práctica

- [ ] Dibuja la tienda del lab de 3 formas: monolito modular, microservicios y serverless. Escribe 3 pros y 3 contras de cada una.
- [ ] En terraform/localstack del lab hay SQS + Lambda: identifica qué parte es event-driven.
- [ ] Escribe un plan de Strangler Fig de 4 pasos para un ERP legado.

## Para ampliar

- <https://martinfowler.com/articles/microservices.html>
- <https://microservices.io/patterns/>

## Cuestionario

[Cuestionario del tema 4](../cuestionarios/tema-04.md)

**Siguiente:** [Tema 5. Integración: APIs, mensajería y sagas](tema-05.md)
