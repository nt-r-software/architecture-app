# Cuestionario · Tema 5. Integración: APIs, mensajería y sagas

**1. ¿Qué verbo HTTP NO es idempotente?**

- A) POST
- B) GET
- C) DELETE
- D) PUT

**2. Código HTTP para «sé quién eres pero no tienes permiso»**

- A) 404
- B) 500
- C) 401
- D) 403

**3. ¿Para qué sirve una DLQ?**

- A) Acelerar la cola principal
- B) Cifrar mensajes
- C) Borrar mensajes antiguos
- D) Guardar los mensajes que fallan repetidamente para revisarlos

**4. Con entrega «at-least-once», el consumidor debe ser…**

- A) Escrito en Java
- B) Idempotente
- C) Síncrono
- D) Stateless obligatoriamente

**5. ¿Qué es una saga?**

- A) Un log de errores
- B) Una transacción larga en pasos locales con compensaciones
- C) Un tipo de base de datos
- D) Un framework de frontend

**6. El patrón outbox resuelve…**

- A) El versionado de APIs
- B) El cacheo de consultas
- C) Guardar un cambio y publicar su evento sin perder ninguno (dual write)
- D) La autenticación entre servicios

**7. ¿Cuándo encaja mejor gRPC?**

- A) Enviar emails
- B) Comunicación interna entre servicios, rápida y tipada
- C) APIs públicas para navegadores sin proxy
- D) Guardar ficheros

**8. ¿Qué ventaja da GraphQL?**

- A) Es siempre más rápido que REST
- B) No necesita servidor
- C) El cliente pide exactamente los campos que necesita
- D) Sustituye a la base de datos

**9. Kafka se diferencia de una cola clásica en que…**

- A) Es un log: los mensajes se conservan y se pueden releer
- B) No ordena los mensajes
- C) Solo admite un consumidor
- D) Borra el mensaje al leerlo

**10. ¿Qué hace un API Gateway?**

- A) Hace backups
- B) Compila el código
- C) Punto de entrada: autenticación, rate limiting y enrutado
- D) Guarda los datos de la API

**11. Un «breaking change» en una API es…**

- A) Un parche de seguridad
- B) Una mejora de rendimiento
- C) Un cambio en los logs
- D) Un cambio que rompe a los clientes existentes

**12. En Black Friday el envío de emails (síncrono) tumba el checkout. Solución…**

- A) Escalar verticalmente el servidor de email
- B) Aumentar el timeout a 60 s
- C) Pasar el envío de emails a una cola asíncrona
- D) Quitar los emails

**13. ¿Qué es un BFF?**

- A) Un framework de frontend
- B) Una herramienta de monitorización
- C) Un backend a medida para cada tipo de frontend
- D) Un tipo de base de datos

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **A**. Repetir un POST puede crear dos recursos. Se soluciona con Idempotency-Key.
2. **D**. 401 = no autenticado; 403 = autenticado sin permiso.
3. **D**. Evita que un mensaje veneno bloquee la cola. Ponle alarma.
4. **B**. El mismo mensaje puede llegar dos veces.
5. **B**. Si falla el cobro, se libera el stock (compensación).
6. **C**. Evento y cambio en la misma transacción; otro proceso publica.
7. **B**. Protobuf + HTTP/2: rápido y con contrato fuerte.
8. **C**. Útil con muchos clientes distintos (web, móvil).
9. **A**. Retención configurable y varios grupos de consumidores.
10. **C**. Kong, Amazon API Gateway, Apigee…
11. **D**. Quitar o renombrar un campo. Requiere nueva versión.
12. **C**. Lo no crítico, asíncrono: el checkout no debe depender del email.
13. **C**. Backend for Frontend: uno para móvil, otro para web.

</details>
