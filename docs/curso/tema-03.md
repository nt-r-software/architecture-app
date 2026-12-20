# Tema 3. Principios de diseño: SOLID, DDD y hexagonal

**Prioridad:** Crítico · **Tiempo:** 1 h 30

> Buen diseño = alta cohesión y bajo acoplamiento: cada pieza hace una cosa bien y depende lo menos posible de las demás. Todo lo demás (SOLID, DDD, hexagonal) son formas de conseguirlo.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. Cohesión y acoplamiento"]
  P1["2. SOLID"]
  P2["3. KISS, DRY, YAGNI"]
  P3["4. Capas"]
  P4["5. Hexagonal (puertos y adaptadores)"]
  P5["6. Clean / Onion Architecture"]
  P6["7. DDD estratégico"]
  P7["8. DDD táctico"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **Cohesión y acoplamiento.** Cohesión: lo que cambia junto, vive junto. Acoplamiento: cuánto se rompe una pieza si cambias otra. Buscas alta cohesión y bajo acoplamiento.
2. **SOLID.** 5 principios de diseño orientado a objetos: responsabilidad única, abierto/cerrado, sustitución de Liskov, segregación de interfaces e inversión de dependencias.
3. **KISS, DRY, YAGNI.** Hazlo simple; no repitas conocimiento; no construyas lo que aún no necesitas. Los tres frenan la sobreingeniería.
4. **Capas.** Presentación → negocio → datos. Cada capa solo habla con la de abajo. Sencillo, pero el negocio acaba dependiendo de la base de datos.
5. **Hexagonal (puertos y adaptadores).** El dominio en el centro, sin saber nada de frameworks. Habla con el exterior por puertos (interfaces) que implementan adaptadores (REST, SQL, Kafka). Cambiar de BD no toca el negocio.
6. **Clean / Onion Architecture.** La misma idea en círculos: las dependencias SIEMPRE apuntan hacia dentro, hacia el dominio. Entidades → casos de uso → adaptadores → frameworks.
7. **DDD estratégico.** Domain-Driven Design: partir el negocio en subdominios y bounded contexts, cada uno con su lenguaje ubicuo. «Cliente» no significa lo mismo en Ventas que en Soporte.
8. **DDD táctico.** Dentro de un contexto: entidades (con identidad), value objects (sin identidad, inmutables), agregados (frontera de consistencia), repositorios y eventos de dominio.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Explicar acoplamiento y cohesión con un ejemplo<br>☐ Decir qué significa cada letra de SOLID<br>☐ KISS, DRY y YAGNI |
| **Junior** | ☐ Dibujar una arquitectura hexagonal con puertos y adaptadores<br>☐ Inyección de dependencias<br>☐ Distinguir entidad y value object |
| **Senior** | ☐ Encontrar bounded contexts con un Event Storming<br>☐ Diseñar agregados pequeños<br>☐ Context map: shared kernel, ACL, customer/supplier |
| **Experto** | ☐ Usar DDD para decidir los límites de microservicios<br>☐ Saber cuándo NO aplicar DDD (CRUD simple)<br>☐ Medir acoplamiento (dependencias, cambios conjuntos en git) |

## Esquema: Arquitectura hexagonal: puertos y adaptadores

`src/ (estructura de paquetes)`

```text
pedidos/
├── dominio/
│   ├── Pedido.java           agregado (reglas de negocio)
│   ├── Dinero.java           value object
│   └── PedidoCreado.java     evento de dominio
├── aplicacion/
│   ├── CrearPedido.java      caso de uso
│   └── puertos/
│       ├── RepositorioPedidos.java   (interfaz)
│       └── PasarelaPago.java         (interfaz)
└── infraestructura/
    ├── rest/PedidoController.java     adaptador de entrada
    ├── sql/RepositorioPostgres.java   adaptador de salida
    └── pagos/StripeAdapter.java       adaptador de salida
```

1. **Dominio** (Domain): El corazón: sin imports de Spring, SQL ni HTTP.
2. **Casos de uso** (Application services): Orquestan el dominio para cumplir una acción de usuario.
3. **Puertos** (Ports): Interfaces que el núcleo define y necesita.
4. **Adaptador de entrada** (Driving adapter): Traduce HTTP a una llamada al caso de uso.
5. **Adaptadores de salida** (Driven adapters): Implementan los puertos con tecnología concreta. Cambiables.

## Casos: ¿qué harías?

<details><summary><b>Cambiar de MySQL a PostgreSQL obliga a tocar el 60 % del código</b></summary>

1. ¿El negocio usa SQL directamente?
2. Introducir puertos (repositorios) y adaptadores
3. Tests del dominio sin base de datos

**Clave:** Dominio acoplado a la infraestructura. Hexagonal lo resuelve.

</details>

<details><summary><b>La entidad «Cliente» tiene 80 campos y todos la tocan</b></summary>

1. ¿Qué contextos la usan? (ventas, facturación, soporte)
2. Un modelo de cliente por bounded context
3. Comunicar por eventos o IDs

**Clave:** Modelo único gigante: hay que partir por contextos (DDD).

</details>

<details><summary><b>Para un CRUD de 3 tablas alguien propone DDD + CQRS + event sourcing</b></summary>

1. ¿Hay lógica de negocio compleja?
2. ¿Lo necesitamos hoy? (YAGNI)
3. Coste de equipo y mantenimiento

**Clave:** Sobreingeniería: la complejidad de la solución debe igualar la del problema.

</details>

## Así suena un arquitecto

- **«Esto está muy acoplado»**  
  Cambiar una cosa obliga a cambiar muchas otras. La crítica de diseño más habitual.
- **«Viola el Single Responsibility»**  
  La clase o servicio tiene más de un motivo para cambiar.
- **«El dominio no debería saber nada de la base de datos»**  
  Idea central de hexagonal/clean: el negocio no importa librerías de infraestructura.
- **«¿Cuál es el bounded context?»**  
  En qué parte del negocio estamos y con qué lenguaje. Base para partir en servicios.
- **«Pongamos una capa anticorrupción»**  
  ACL: un traductor para que el modelo de un sistema legado no contamine el tuyo.
- **«YAGNI, no lo generalices todavía»**  
  No añadas flexibilidad para casos que nadie ha pedido.

## Trucos

- SOLID: Single responsibility, Open/closed, Liskov, Interface segregation, Dependency inversion.
- Hexagonal en una frase: el negocio en el centro, todo lo demás es un enchufe.
- Agregado = lo que tiene que ser consistente en la misma transacción. Pequeño mejor que grande.
- DRY va de conocimiento duplicado, no de líneas parecidas. Duplicar un poco a veces desacopla.
- Lenguaje ubicuo: si negocio dice «póliza», el código dice Poliza, no InsuranceContractEntity.

## Práctica

- [ ] Coge la app de ejemplo del lab y dibuja dónde irían puertos y adaptadores.
- [ ] Haz un Event Storming en papel de una tienda online: eventos naranjas («Pedido realizado»), comandos azules, agregados amarillos.
- [ ] Escribe el context map de la tienda: Catálogo, Pedidos, Pagos, Envíos.

## Para ampliar

- <https://alistair.cockburn.us/hexagonal-architecture/>
- <https://martinfowler.com/bliki/BoundedContext.html>

## Cuestionario

[Cuestionario del tema 3](../cuestionarios/tema-03.md)

**Siguiente:** [Tema 4. Estilos arquitectónicos: del monolito a los microservicios](tema-04.md)
