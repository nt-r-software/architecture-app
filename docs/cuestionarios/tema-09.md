# Cuestionario · Tema 9. Seguridad, observabilidad y arquitectura evolutiva

**1. Autenticación vs autorización…**

- A) Quién eres vs qué puedes hacer
- B) Qué puedes hacer vs quién eres
- C) Son lo mismo
- D) Contraseña vs usuario

**2. Un JWT…**

- A) Está siempre cifrado
- B) Solo funciona en AWS
- C) Está firmado, pero cualquiera puede leer su contenido
- D) Guarda la contraseña del usuario

**3. OpenID Connect añade a OAuth 2.0…**

- A) Balanceo de carga
- B) Colas de mensajes
- C) Cifrado de discos
- D) Identidad: saber quién es el usuario

**4. ¿Qué es Zero Trust?**

- A) No usar contraseñas
- B) Desconectar internet
- C) No confiar en ningún proveedor cloud
- D) No confiar por estar dentro de la red: verificar cada petición

**5. ¿Qué significa la «S» de STRIDE?**

- A) SQL injection
- B) Security
- C) Spoofing (suplantación)
- D) Scaling

**6. Los tres pilares de la observabilidad son…**

- A) CPU, RAM y disco
- B) Dev, pre y pro
- C) Métricas, logs y trazas
- D) Alertas, dashboards y emails

**7. ¿Para qué sirve una traza distribuida?**

- A) Contar usuarios
- B) Cifrar el tráfico
- C) Seguir una petición a través de todos los servicios
- D) Hacer backups

**8. Una fitness function es…**

- A) Una métrica de CPU
- B) Un test automático que comprueba una característica de arquitectura
- C) Un indicador de rendimiento del equipo
- D) Una función Lambda de gimnasio

**9. Encuentran una clave de AWS en GitHub. Lo primero…**

- A) Borrar el commit y olvidarlo
- B) Revocarla y rotarla inmediatamente
- C) Hacer el repo privado
- D) Esperar a ver si alguien la usa

**10. SLO vs SLA…**

- A) Son lo mismo
- B) SLO mide coste y SLA latencia
- C) SLO es el objetivo interno; SLA el acuerdo con el cliente con penalización
- D) SLA es interno y SLO externo

**11. La deuda técnica…**

- A) Son bugs de seguridad únicamente
- B) Es el dinero que se debe al proveedor
- C) Son atajos que habrá que pagar después con trabajo extra
- D) Es el coste de las licencias

**12. Mínimo privilegio significa…**

- A) Dar solo los permisos imprescindibles
- B) Quitar todos los permisos
- C) Usar un único usuario para todo
- D) Dar permisos de admin para no bloquear

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **A**. Primero te identificas; luego se comprueban tus permisos.
2. **C**. Nunca metas secretos en un JWT.
3. **D**. OAuth autoriza; OIDC autentica.
4. **D**. Cada llamada se autentica y autoriza.
5. **C**. Spoofing, Tampering, Repudiation, Information disclosure, DoS, Elevation of privilege.
6. **C**. OpenTelemetry cubre los tres.
7. **C**. Con un trace ID propagado de servicio en servicio.
8. **B**. Ej.: ArchUnit falla si el dominio importa la BD.
9. **B**. Luego CloudTrail, escáner de secretos y OIDC en vez de claves.
10. **C**. El SLO suele ser más exigente que el SLA.
11. **C**. Se registra, se prioriza y se paga poco a poco.
12. **A**. Reduce el daño si una credencial se filtra.

</details>
