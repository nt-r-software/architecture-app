# Cuestionario · Tema 3. Principios de diseño: SOLID, DDD y hexagonal

**1. ¿Qué buscamos en un buen diseño?**

- A) Muchas dependencias entre módulos
- B) Alta cohesión y bajo acoplamiento
- C) Todo en una sola clase
- D) Alto acoplamiento y baja cohesión

**2. La «S» de SOLID significa…**

- A) Responsabilidad única: un solo motivo para cambiar
- B) Seguridad ante todo
- C) Simplicidad
- D) Servicios sin estado

**3. La «D» de SOLID (inversión de dependencias) dice…**

- A) Duplicar código cuando haga falta
- B) Documentar cada clase
- C) Desplegar a diario
- D) Depender de abstracciones, no de implementaciones concretas

**4. En arquitectura hexagonal, un «puerto» es…**

- A) Un servidor web
- B) Una interfaz por la que el dominio habla con el exterior
- C) Un puerto TCP
- D) Un contenedor Docker

**5. ¿Qué consigues con hexagonal / clean architecture?**

- A) Que el dominio no dependa de frameworks ni de la base de datos
- B) Usar solo microservicios
- C) Eliminar la necesidad de tests
- D) Que la app vaya más rápido

**6. Un «bounded context» en DDD es…**

- A) Una transacción de base de datos
- B) Un límite donde un modelo y sus términos tienen un significado único
- C) El límite de memoria de un servicio
- D) Una subred privada

**7. ¿Cuál es un value object?**

- A) Un controlador REST
- B) Dinero(10, EUR): sin identidad e inmutable
- C) El repositorio de pedidos
- D) Cliente con id 123

**8. Un agregado en DDD es…**

- A) Una tabla con muchas columnas
- B) Un grupo de objetos que se cambia como una unidad consistente
- C) Una consulta SQL con GROUP BY
- D) Un microservicio

**9. ¿Qué es una capa anticorrupción (ACL)?**

- A) Una lista de control de acceso de red
- B) Un antivirus
- C) Un firewall de aplicaciones
- D) Un traductor que protege tu modelo del modelo de otro sistema

**10. YAGNI significa…**

- A) Haz todo configurable
- B) Usa siempre el último framework
- C) No construyas lo que todavía no necesitas
- D) Repite el código si es más rápido

**11. DRY trata sobre…**

- A) No duplicar conocimiento o reglas de negocio
- B) No escribir comentarios
- C) No usar bases de datos
- D) Desplegar sin pruebas

**12. ¿Qué es el Event Storming?**

- A) Un taller con post-its para descubrir eventos y procesos de negocio
- B) Un test de carga
- C) Una tormenta de eventos que tumba Kafka
- D) Un patrón de caché

**13. Proponen DDD + CQRS + event sourcing para un CRUD de 3 tablas. Es…**

- A) Obligatorio en la nube
- B) Sobreingeniería: la complejidad no se corresponde con el problema
- C) Lo mínimo recomendable
- D) La única forma correcta

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **B**. Cada módulo hace una cosa bien y depende poco de los demás.
2. **A**. Single Responsibility Principle.
3. **D**. El negocio depende de una interfaz Repositorio, no de PostgreSQL.
4. **B**. Los adaptadores (REST, SQL, Kafka) implementan los puertos.
5. **A**. Puedes cambiar la BD o probar el negocio sin infraestructura.
6. **B**. «Producto» significa cosas distintas en Catálogo y en Almacén.
7. **B**. Dos Dinero(10, EUR) son iguales; dos clientes con el mismo nombre no.
8. **B**. Pedido y sus líneas: todo cambio pasa por la raíz (Pedido).
9. **D**. Típica al integrarse con legados.
10. **C**. You Aren't Gonna Need It: freno a la sobreingeniería.
11. **A**. La regla del IVA vive en un sitio. Duplicar código parecido a veces está bien.
12. **A**. Eventos en naranja, comandos en azul, agregados en amarillo.
13. **B**. Complejidad accidental. KISS y YAGNI.

</details>
