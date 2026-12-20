# Cuestionario · Tema 11. Travel tech: arquitectura de una cadena hotelera

**1. ¿Qué sistema tiene el inventario y las reservas de TODA la cadena?**

- A) CRS
- B) PMS
- C) GDS
- D) CRM

**2. ¿Qué es ARI?**

- A) Un tipo de base de datos
- B) Disponibilidad, tarifas e inventario que se publican a los canales
- C) Un protocolo de pagos
- D) Un informe de ocupación

**3. ¿Para qué sirve un channel manager?**

- A) Repartir ARI a las OTAs y recibir sus reservas
- B) Calcular las nóminas
- C) Cobrar con tarjeta
- D) Gestionar el check-in

**4. Look-to-book de 1000:1 significa que…**

- A) Hay 1000 hoteles
- B) La web tarda 1000 ms
- C) Hay 1000 búsquedas por cada reserva: necesitas caché
- D) Hay 1000 reservas por búsqueda

**5. ¿Cuál es la causa típica del overbooking entre canales?**

- A) Demasiada caché en el navegador
- B) Tener muchas habitaciones
- C) ARI desactualizado: un canal vende lo que ya no está libre
- D) Usar REST en vez de SOAP

**6. Amadeus, Sabre y Travelport son…**

- A) Pasarelas de pago
- B) OTAs
- C) PMS
- D) GDS

**7. RevPAR es…**

- A) El precio máximo de una habitación
- B) Ingresos por habitación disponible (ocupación × ADR)
- C) El número de reservas por día
- D) Un sistema de reservas

**8. Para cumplir PCI-DSS con menos esfuerzo se suele…**

- A) Guardar la tarjeta cifrada en la BD de reservas
- B) Guardar solo el CVV
- C) Pedir la tarjeta por email
- D) Tokenizar la tarjeta con el proveedor de pagos y no guardarla

**9. El estándar XML del sector para mensajes de reservas es…**

- A) GraphQL
- B) AsyncAPI
- C) UML
- D) OpenTravel (mensajes OTA_…)

**10. Para migrar el PMS de cientos de hoteles conviene…**

- A) Reescribirlo desde cero sin legado
- B) Oleadas hotel a hotel con una capa anticorrupción (Strangler Fig)
- C) Mantener los dos para siempre sin sincronizar
- D) Cambiarlo todo el mismo día en agosto

<details><summary><b>Soluciones</b> (ábrelas solo al terminar)</summary>

1. **A**. El PMS es de cada hotel; el CRS es central.
2. **B**. Availability, Rates and Inventory.
3. **A**. Una sola integración en vez de una por OTA.
4. **C**. Las búsquedas no deben ir contra el CRS directamente.
5. **C**. Sincronización rápida del inventario y descuento atómico en el CRS.
6. **D**. Conectan con agencias de viaje de todo el mundo.
7. **B**. Métrica clave del revenue management.
8. **D**. Si no tocas tarjetas, el alcance de PCI se reduce mucho.
9. **D**. OTA_HotelAvailRQ, OTA_HotelResNotifRQ…
10. **B**. Incremental y fuera de temporada alta.

</details>
