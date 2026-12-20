# Cuestionario · Tema 7. Escalabilidad, rendimiento y resiliencia

**1. Escalar horizontalmente es…**

- A) Cambiar de región
- B) Poner más RAM a la misma máquina
- C) Añadir más instancias iguales
- D) Reescribir la app

**2. ¿Por qué se mira el p99 y no la media de latencia?**

- A) Porque es más fácil de calcular
- B) Porque lo exige AWS
- C) Porque la media siempre es mayor
- D) Porque la media esconde las peticiones más lentas

**3. ¿Qué hace un circuit breaker?**

- A) Corta la luz del servidor
- B) Deja de llamar temporalmente a un servicio que falla
- C) Reinicia la base de datos
- D) Cifra el tráfico

**4. ¿Para qué se añade jitter a los reintentos?**

- A) Para ahorrar memoria
- B) Para cifrar las peticiones
- C) Para que los clientes no reintenten todos a la vez
- D) Para que los reintentos sean más rápidos

**5. Al pasar a 4 instancias los usuarios pierden la sesión. Causa…**

- A) Falta CPU
- B) La sesión se guarda en la memoria de cada instancia
- C) El balanceador está roto
- D) La base de datos es lenta

**6. RPO significa…**

- A) Peticiones por segundo
- B) Coste por hora
- C) Cuántos datos (en tiempo) puedes permitirte perder
- D) Cuánto tardas en recuperarte

**7. 99,9 % de disponibilidad anual equivale aproximadamente a…**

- A) 52 minutos al año
- B) 5 minutos al año
- C) 3,6 días al año
- D) 8,7 horas de caída al año

**8. ¿Qué es un SPOF?**

- A) Una política de seguridad
- B) Un componente que si falla, tumba todo el sistema
- C) Una prueba de rendimiento
- D) Un tipo de balanceador

**9. La estrategia de DR más barata (y con más RTO) es…**

- A) Multi-región activo-activo
- B) Warm standby
- C) Backup & restore
- D) Pilot light

**10. El patrón bulkhead consiste en…**

- A) Comprimir datos
- B) Cachear en el navegador
- C) Unir servicios en uno
- D) Aislar recursos para que un fallo no afecte a todo

**11. 10 millones de peticiones al día son aproximadamente…**

- A) 1 millón por segundo
- B) Unas 115 peticiones por segundo de media
- C) 10 000 por segundo
- D) 1 por segundo

**12. Degradación elegante significa…**

- A) Quitar funcionalidades cada versión
- B) Que el sistema se apague poco a poco
- C) Bajar la calidad de las imágenes siempre
- D) Seguir dando lo principal aunque falle algo secundario

**13. ¿Qué es chaos engineering?**

- A) Un patrón de base de datos
- B) Borrar datos al azar en producción sin control
- C) Provocar fallos controlados para comprobar que el sistema resiste
- D) Programar sin planificación

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **C**. Scale out. Exige servicios sin estado.
2. **D**. El 1 % más lento son usuarios reales enfadados.
3. **B**. Evita fallos en cascada y da un fallback.
4. **C**. Evita la estampida (thundering herd).
5. **B**. Llévala a Redis o usa tokens: servicio stateless.
6. **C**. RTO es el tiempo de recuperación.
7. **D**. 99,99 % ≈ 52 min; 99 % ≈ 3,65 días.
8. **B**. Single Point of Failure. Se elimina con redundancia.
9. **C**. Orden de coste: backup & restore < pilot light < warm standby < activo-activo.
10. **D**. Como los compartimentos estancos de un barco.
11. **B**. Un día ≈ 86 400 s. Y para el pico, multiplica.
12. **D**. Sin recomendaciones, la tienda sigue vendiendo.
13. **C**. Game days, Chaos Monkey, AWS Fault Injection Service.

</details>
