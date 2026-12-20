# Cuestionario · Tema 10. Entrevista de diseño de sistemas y cómo hablar como arquitecto

**1. Primer paso en una entrevista de diseño de sistemas…**

- A) Escribir código
- B) Elegir la base de datos
- C) Dibujar los microservicios
- D) Aclarar requisitos funcionales y no funcionales

**2. ¿Para qué se hacen estimaciones (back-of-the-envelope)?**

- A) Para impresionar con matemáticas
- B) Para calcular el sueldo
- C) No sirven para nada
- D) Para dimensionar: peticiones/s, almacenamiento, ancho de banda

**3. ¿Qué significa STAR en las preguntas de experiencia?**

- A) Seguridad, Test, API, Red
- B) Situación, Tarea, Acción, Resultado
- C) Sistema, Tiempo, Arquitectura, Riesgo
- D) Start, Test, Apply, Review

**4. Te preguntan algo que no sabes. Lo mejor es…**

- A) Quedarte en silencio
- B) Inventarte una respuesta segura
- C) Cambiar de tema
- D) Decirlo y razonar en voz alta desde principios

**5. «¿Y si hay 100 veces más tráfico?» te están pidiendo…**

- A) Que reduzcas los requisitos
- B) Que digas que no es posible
- C) Identificar cuellos de botella y cómo escalar
- D) Que cambies de proveedor cloud

**6. ¿Cómo cierras un diseño en la entrevista?**

- A) Borras la pizarra
- B) Dices «y ya está»
- C) Resumes decisiones, trade-offs y qué mejorarías con más tiempo
- D) Pides la siguiente pregunta

**7. En un acortador de URLs, ¿qué domina normalmente?**

- A) Las lecturas (redirecciones) sobre las escrituras
- B) Las subidas de vídeo
- C) Los pagos
- D) Las escrituras sobre las lecturas

**8. Para «dar el pego» con la jerga, lo importante es…**

- A) Usar cada término solo si sabes explicarlo con un ejemplo
- B) Hablar solo en inglés
- C) Usar el máximo de siglas posible
- D) Evitar cualquier término técnico

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **D**. Y acotar el alcance.
2. **D**. Los números guían decisiones: ¿hace falta sharding?, ¿caché?
3. **B**. Con números en el resultado.
4. **D**. Inventar se nota; razonar puntúa.
5. **C**. Caché, réplicas, sharding, colas, CDN… con sus trade-offs.
6. **C**. Demuestra que priorizas y conoces los límites de tu diseño.
7. **A**. Ratio lectura/escritura alto → caché y réplicas.
8. **A**. La jerga sin fondo se detecta en la segunda pregunta.

</details>
