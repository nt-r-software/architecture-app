# Cuestionario · Tema 4. Estilos arquitectónicos: del monolito a los microservicios

**1. ¿Qué es un monolito modular?**

- A) Una app serverless
- B) Un único despliegue dividido en módulos con fronteras claras
- C) Un monolito sin módulos
- D) Varios microservicios con una BD compartida

**2. Una característica clave de los microservicios es…**

- A) Se despliegan siempre juntos
- B) Despliegue independiente y datos propios de cada servicio
- C) Todos comparten la misma base de datos
- D) Están escritos en el mismo lenguaje

**3. Si para desplegar Pedidos hay que desplegar a la vez Pagos y Stock, tienes…**

- A) Microservicios bien hechos
- B) Una arquitectura serverless
- C) Un sistema event-driven
- D) Un monolito distribuido

**4. El patrón Strangler Fig sirve para…**

- A) Migrar un legado poco a poco detrás de una fachada
- B) Cifrar datos
- C) Escalar bases de datos
- D) Hacer pruebas de carga

**5. ¿Qué hace CQRS?**

- A) Replica la base de datos
- B) Cifra las consultas
- C) Comprime los mensajes
- D) Separa el modelo de escritura del de lectura

**6. En Event Sourcing, ¿qué se guarda?**

- A) Solo el estado final
- B) Una foto diaria de la BD
- C) La secuencia de eventos que cambiaron el estado
- D) Solo los logs de error

**7. Coreografía vs orquestación: en la coreografía…**

- A) Un servicio central llama a los demás en orden
- B) No hay eventos
- C) Cada servicio reacciona a eventos sin un director central
- D) Todo es síncrono

**8. Principal inconveniente de serverless (Lambda)…**

- A) No escala
- B) Arranques en frío, límites y dependencia del proveedor
- C) Tienes que parchear el sistema operativo
- D) Pagas aunque no se use

**9. Una startup de 4 personas debería empezar normalmente con…**

- A) Un monolito (modular) bien estructurado
- B) Una service mesh
- C) Multi-región activo-activo
- D) 20 microservicios

**10. ¿Qué es SOA?**

- A) Un servicio de AWS
- B) Un tipo de base de datos
- C) Arquitectura orientada a servicios, a menudo con un bus central (ESB)
- D) Un protocolo de red

**11. El «blast radius» se reduce…**

- A) Poniendo todo en un servidor
- B) Aislando componentes para que un fallo afecte a menos cosas
- C) Eliminando los backups
- D) Usando una única cuenta cloud

**12. Una arquitectura orientada a eventos da sobre todo…**

- A) Depuración más sencilla
- B) Menos componentes
- C) Desacoplamiento entre productores y consumidores
- D) Consistencia fuerte inmediata

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **B**. Buen punto de partida para la mayoría de equipos.
2. **B**. Database per service y despliegue independiente.
3. **D**. Lo peor de los dos mundos: red y acoplamiento.
4. **A**. Nunca el big bang rewrite.
5. **D**. Command Query Responsibility Segregation.
6. **C**. Como un extracto bancario: el saldo se calcula.
7. **C**. En orquestación, un componente (ej. Step Functions) dirige.
8. **B**. A cambio: cero servidores que gestionar y pago por uso.
9. **A**. «Monolith first»: extrae servicios cuando conozcas el dominio.
10. **C**. Precursora de los microservicios, con servicios más grandes y bus central.
11. **B**. Servicios, cuentas y celdas separadas limitan el daño.
12. **C**. A cambio, más difícil de seguir: hace falta buena observabilidad.

</details>
