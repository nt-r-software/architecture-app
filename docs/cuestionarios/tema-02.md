# Cuestionario · Tema 2. Diagramas y esquemas: C4, UML y ADR

**1. ¿Cuáles son los 4 niveles del modelo C4?**

- A) Cliente, Controlador, Caché, Cola
- B) Clases, Casos de uso, Capas, Cloud
- C) Conceptual, Lógico, Físico, Código
- D) Contexto, Contenedores, Componentes, Código

**2. En C4, un «contenedor» es…**

- A) Un bucket de S3 únicamente
- B) Siempre un contenedor Docker
- C) Cualquier cosa desplegable: una app, una BD, una función
- D) Una clase Java

**3. Para explicar el orden de llamadas de un login con SSO, usas…**

- A) Un diagrama de contexto
- B) Un diagrama de secuencia
- C) Un diagrama de despliegue
- D) Un diagrama ER

**4. ¿Qué debería indicar cada flecha de un diagrama de contenedores?**

- A) Solo el color del equipo
- B) Nada, las flechas se explican solas
- C) El coste mensual
- D) Qué hace y con qué protocolo (ej.: «Envía pedidos [HTTPS/JSON]»)

**5. ¿A quién va dirigido sobre todo el diagrama de contexto?**

- A) A todo el mundo, incluido negocio
- B) Solo a los DBA
- C) Solo a quien programa la clase
- D) Al proveedor cloud

**6. ¿Qué es arc42?**

- A) Una plantilla de documentación de arquitectura con 12 secciones
- B) Un lenguaje de programación
- C) Un patrón de microservicios
- D) Un servicio de AWS

**7. Ventaja principal de los «diagramas como código» (Mermaid, PlantUML)…**

- A) Son más bonitos
- B) Los genera la nube automáticamente
- C) Se versionan en git y se revisan junto al código
- D) No necesitan leyenda

**8. Tu diagrama tiene 40 cajas y nadie lo entiende. ¿Qué haces?**

- A) Partirlo por niveles y públicos (contexto, contenedores…)
- B) Imprimirlo en A0
- C) Añadir más colores
- D) Hacer la letra más pequeña

**9. Un diagrama de despliegue muestra…**

- A) Las clases y sus métodos
- B) Dónde se ejecuta cada pieza: red, zonas, servidores, clúster
- C) El orden de las llamadas
- D) Las historias de usuario

**10. ¿Qué es un diagrama ER?**

- A) Uno de entornos y regiones
- B) Uno de eventos y respuestas
- C) Uno de entidades y relaciones del modelo de datos
- D) Uno de errores y reintentos

**11. ¿Por qué es importante la leyenda en un diagrama?**

- A) Hace que el diagrama pese menos
- B) Es obligatoria por ley
- C) Sirve para poner el logo de la empresa
- D) Explica qué significan colores, formas y líneas

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Como hacer zoom en un mapa: del sistema entero al código.
2. **C**. No confundir con Docker: es una unidad que se ejecuta o almacena datos.
3. **B**. Lo que pasa en el tiempo se cuenta con secuencia.
4. **D**. Verbo + protocolo. Y si es síncrona o asíncrona.
5. **A**. Es la vista más abstracta: qué es el sistema y con quién habla.
6. **A**. Contexto, restricciones, estrategia, vistas, decisiones, riesgos, glosario…
7. **C**. Si viven con el código, se actualizan en la misma PR.
8. **A**. Mezclar niveles de abstracción es el error más común.
9. **B**. La vista física: VPC, subredes, AZ, balanceador, nodos.
10. **C**. Cliente 1—N Pedido: cardinalidades entre entidades.
11. **D**. Sin leyenda, una línea discontinua puede significar cualquier cosa.

</details>
