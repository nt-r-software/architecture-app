# Cuestionario · Tema 1. Qué hace un arquitecto de software

**1. ¿Cuál de estos es un requisito NO funcional?**

- A) El cliente recibe un email al registrarse
- B) El 99 % de las peticiones responde en menos de 300 ms
- C) El admin puede exportar pedidos a Excel
- D) El usuario puede pagar con tarjeta

**2. ¿Qué es un trade-off?**

- A) Una herramienta para dibujar diagramas
- B) Un error de diseño que hay que corregir
- C) Ganar algo a cambio de renunciar a otra cosa
- D) Un tipo de base de datos

**3. ¿Qué contiene un ADR?**

- A) Contexto, decisión, alternativas y consecuencias
- B) Solo el diagrama final
- C) El código fuente de la decisión
- D) La lista de tareas del sprint

**4. «Rápido» como requisito es un problema porque…**

- A) Solo aplica a bases de datos
- B) Lo decide siempre el proveedor cloud
- C) No se puede medir ni comprobar
- D) Es demasiado exigente

**5. Según la ley de Conway…**

- A) Todo sistema tiende al desorden
- B) Añadir gente a un proyecto retrasado lo retrasa más
- C) Cada 18 meses se duplica la potencia de cómputo
- D) Los sistemas reflejan la estructura de comunicación de la organización

**6. Ante «diseña una app como Uber», lo PRIMERO es…**

- A) Decir que se hará en Kubernetes
- B) Dibujar los microservicios
- C) Elegir la base de datos
- D) Preguntar requisitos: usuarios, volumen, qué es crítico

**7. ¿Qué diferencia una decisión de «dos direcciones»?**

- A) La toman dos personas
- B) Se puede deshacer barato, así que se decide rápido
- C) Necesita dos ADRs
- D) Afecta a dos sistemas

**8. Un arquitecto empresarial se centra en…**

- A) La configuración de un servidor concreto
- B) Programar el frontend
- C) El código de una sola clase
- D) El conjunto de sistemas de toda la empresa y su alineación con la estrategia

**9. ¿Qué es un stakeholder?**

- A) Un tipo de servidor
- B) El jefe de proyecto únicamente
- C) Un accionista de la empresa proveedora
- D) Cualquier persona o grupo con interés o influencia en el sistema

**10. Un proyecto «greenfield» es…**

- A) Uno sostenible ecológicamente
- B) Uno que empieza desde cero, sin sistemas previos
- C) Uno que ya está en producción
- D) Uno que usa solo software libre

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **B**. Los no funcionales dicen cómo de bien: rendimiento, disponibilidad, seguridad… y llevan número.
2. **C**. Toda decisión de arquitectura tiene uno: la caché da velocidad a cambio de frescura del dato.
3. **A**. Architecture Decision Record: el porqué de una decisión, para quien venga después.
4. **C**. Requisito no funcional sin número = deseo. Hay que cuantificarlo (p99 < 300 ms).
5. **D**. Tres equipos tienden a producir tres componentes. Por eso arquitectura y organización van juntas.
6. **D**. Sin requisitos no hay diseño. Las preguntas iniciales cuentan mucho en una entrevista.
7. **B**. Las irreversibles merecen análisis; las reversibles, velocidad.
8. **D**. Mira el mapa completo: qué sistemas hay, cuáles se retiran, qué estándares se siguen.
9. **D**. Negocio, usuarios, seguridad, operaciones, legal… todos tienen algo que decir.
10. **B**. Brownfield, en cambio, convive con sistemas existentes.

</details>
