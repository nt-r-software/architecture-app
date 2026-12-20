# Cuestionario · Tema 8. Arquitectura cloud: AWS Well-Architected

**1. ¿Cuántos pilares tiene AWS Well-Architected?**

- A) 6
- B) 5
- C) 10
- D) 4

**2. ¿Cuál NO es un pilar de Well-Architected?**

- A) Optimización de costes
- B) Sostenibilidad
- C) Portabilidad
- D) Fiabilidad

**3. Una zona de disponibilidad (AZ) es…**

- A) Un país
- B) Una cuenta de AWS
- C) Una subred pública
- D) Uno o más centros de datos aislados dentro de una región

**4. Según el modelo de responsabilidad compartida, ¿quién parchea el SO de una EC2?**

- A) Nadie, no hace falta
- B) Tú (el cliente)
- C) El fabricante del hardware
- D) AWS

**5. «Lift-and-shift» es…**

- A) Migrar a la nube tal cual, sin rediseñar
- B) Eliminar la aplicación
- C) Rediseñar todo como microservicios
- D) Comprar un SaaS

**6. ¿Para qué sirve una landing zone multi-cuenta?**

- A) Tener más regiones
- B) Aislar entornos y equipos con gobierno, seguridad y costes separados
- C) Pagar menos impuestos
- D) Evitar usar IAM

**7. ¿Qué es una SCP?**

- A) Un protocolo de red
- B) Un tipo de instancia
- C) Una política que limita lo que pueden hacer las cuentas de una organización
- D) Un servicio de colas

**8. ¿Qué significa «pets vs cattle»?**

- A) Producción frente a desarrollo
- B) Costes fijos frente a variables
- C) Servidores únicos cuidados a mano frente a servidores iguales y reemplazables
- D) Bases de datos SQL frente a NoSQL

**9. Coste silencioso típico en AWS que conviene vigilar…**

- A) NAT Gateway y transferencia de datos
- B) Las etiquetas
- C) Los usuarios de IAM
- D) Los security groups

**10. ¿Qué es el vendor lock-in?**

- A) Un tipo de cifrado
- B) Un candado de seguridad
- C) Un contrato de soporte
- D) Dependencia de un proveedor que hace caro cambiar

**11. De más control a menos gestión, el orden es…**

- A) Contenedores → Lambda → EC2
- B) Lambda → EC2 → contenedores
- C) Todos dan el mismo control
- D) EC2 → contenedores (ECS/EKS) → Lambda

**12. ¿Qué es FinOps?**

- A) Un servicio de contabilidad de AWS
- B) Un lenguaje de programación financiero
- C) Gestionar y optimizar el coste de la nube entre técnicos y finanzas
- D) Un tipo de base de datos

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **A**. Excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, costes y sostenibilidad.
2. **C**. La portabilidad no es pilar; los 6 son operaciones, seguridad, fiabilidad, rendimiento, coste y sostenibilidad.
3. **D**. Diseña multi-AZ siempre.
4. **B**. AWS asegura la nube; tú lo que pones en ella.
5. **A**. Rehost, una de las 7 R.
6. **B**. Organizations, Control Tower, SCPs.
7. **C**. Service Control Policy: ej. prohibir regiones fuera de la UE.
8. **C**. En la nube, ganado: si falla, se reemplaza.
9. **A**. ~32 $/mes por NAT más el tráfico procesado.
10. **D**. Se acepta a cambio de velocidad; se mitiga donde importa.
11. **D**. Más gestionado = menos trabajo operativo y menos control.
12. **C**. Etiquetas, presupuestos, rightsizing, Savings Plans.

</details>
