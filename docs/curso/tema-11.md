# Tema 11. Travel tech: arquitectura de una cadena hotelera

**Prioridad:** Crítico · **Tiempo:** 1 h 15

> Una cadena hotelera vende las mismas habitaciones por muchos canales a la vez. El reto de arquitectura es que disponibilidad, precios e inventario (ARI) estén sincronizados en todos, sin overbooking y aguantando picos de búsqueda.

## Cómo funciona

```mermaid
flowchart LR
  P0["1. PMS: el hotel por dentro"]
  P1["2. CRS: el inventario central"]
  P2["3. Motor de reservas (web y app)"]
  P3["4. Channel manager"]
  P4["5. GDS, touroperadores y bancos de camas"]
  P5["6. Revenue management"]
  P6["7. Pagos, fidelización y CRM"]
  P7["8. Datos y operación"]
  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6
  P6 --> P7
```

1. **PMS: el hotel por dentro.** Property Management System: check-in, check-out, habitaciones, facturas del huésped. Uno por hotel (Opera, propio…). Es la verdad de lo que pasa en el hotel.
2. **CRS: el inventario central.** Central Reservation System: tiene el inventario y las tarifas de TODOS los hoteles de la cadena y recibe todas las reservas. Es el corazón de la distribución.
3. **Motor de reservas (web y app).** Booking engine: la web y la app de la cadena (canal directo, el más rentable). Muchísimas búsquedas por cada reserva (look-to-book alto): caché obligatoria.
4. **Channel manager.** Reparte ARI (disponibilidad, tarifas e inventario) a las OTAs (Booking, Expedia) y recibe sus reservas. Una actualización de precio tiene que llegar a todos los canales en segundos.
5. **GDS, touroperadores y bancos de camas.** GDS (Amadeus, Sabre, Travelport) para agencias de viaje; touroperadores con cupos (allotments) y bancos de camas (Hotelbeds). Integraciones B2B, muchas en XML (estándar OpenTravel/OTA) y SOAP.
6. **Revenue management.** El RMS decide el precio de cada habitación y día según demanda, ocupación y competencia. Sus decisiones se publican como cambios de tarifa al CRS y de ahí a todos los canales.
7. **Pagos, fidelización y CRM.** Pasarela de pago con tokenización (PCI-DSS: no guardes tarjetas), programa de fidelización (puntos, nivel del cliente) y CRM con el perfil único del huésped (RGPD).
8. **Datos y operación.** Data warehouse para ocupación, ADR y RevPAR; calidad de datos maestros (hoteles, habitaciones, códigos de cada canal); observabilidad de integraciones y alertas si un canal deja de recibir ARI.

## De cero a experto

| Nivel | Qué tienes que dominar |
|---|---|
| **Cero** | ☐ Qué es PMS, CRS, booking engine, channel manager y GDS<br>☐ Qué es una OTA y un touroperador<br>☐ Qué significa ARI |
| **Junior** | ☐ Dibujar el C4 de contexto de una cadena hotelera<br>☐ Explicar overbooking, cupo (allotment) y paridad de tarifas<br>☐ Métricas: ocupación, ADR, RevPAR |
| **Senior** | ☐ Diseñar la publicación de ARI event-driven a todos los canales<br>☐ Evitar el overbooking con concurrencia en el inventario<br>☐ Caché de disponibilidad con look-to-book alto |
| **Experto** | ☐ Modernizar un CRS o PMS legado con Strangler Fig<br>☐ Plataforma de integración B2B (XML/SOAP, REST, eventos) con contratos<br>☐ Arquitectura de datos del huésped: perfil único, consentimientos RGPD, fidelización |

## Esquema: Contexto de una cadena hotelera: quién habla con quién

`Pizarra · distribución hotelera`

```text
  Huésped -> [Web / App: motor de reservas] --+
                                              v
  [Revenue mgmt] --tarifas--> [   CRS: inventario y reservas   ]
                                 |        ^            |
                         ARI (eventos)   reservas      | reservas
                                 v        |            v
                        [Channel manager]         [PMS de cada hotel]
                         /       |       \
                   [Booking] [Expedia] [GDS: Amadeus, Sabre]
  [Pasarela de pago: tokeniza]   [CRM + fidelización]   [Data warehouse]
```

1. **Canal directo** (Booking engine): Web y app propias: el canal más rentable, con muchísimas búsquedas.
2. **El corazón: CRS** (Central Reservation System): Inventario y reservas de toda la cadena. Aquí se evita el overbooking.
3. **Precios** (Revenue management): Decide tarifas y las publica al CRS.
4. **Distribución a terceros** (Channel manager): Empuja ARI a OTAs y GDS y recibe sus reservas.
5. **El hotel** (PMS): Check-in, habitaciones y facturas. Recibe las reservas del CRS.
6. **Alrededor** (Payments, CRM, data): Pagos PCI tokenizados, perfil del huésped y analítica.

## Casos: ¿qué harías?

<details><summary><b>Llega una reserva de Booking de una habitación que ya no estaba libre</b></summary>

1. ¿Cuánto tarda el ARI en llegar al channel manager?
2. ¿El inventario se descuenta en el CRS de forma atómica?
3. Eventos de cambio de inventario + reintentos + alerta de retraso

**Clave:** Overbooking por ARI desactualizado: sincronización lenta o fallida.

</details>

<details><summary><b>Lanzáis una oferta de Black Friday y la web de reservas se cae</b></summary>

1. ¿Cada búsqueda consulta el CRS?
2. Caché de disponibilidad y precios con TTL corto
3. Autoescalado, CDN y rate limiting a bots

**Clave:** Look-to-book altísimo sin caché: las búsquedas tumban el núcleo.

</details>

<details><summary><b>Hay que cambiar el PMS de 400 hoteles</b></summary>

1. Capa anticorrupción: un modelo de reserva propio
2. Migrar por oleadas (hotel a hotel)
3. Strangler Fig y doble escritura temporal con reconciliación

**Clave:** Migración incremental con fronteras claras, nunca big bang en temporada alta.

</details>

<details><summary><b>El mismo cliente aparece 5 veces con datos distintos</b></summary>

1. Datos maestros del huésped (MDM)
2. Reglas de deduplicación (email, documento)
3. Perfil único con consentimientos RGPD

**Clave:** Mala calidad de datos: afecta a fidelización, marketing y legal.

</details>

## Así suena un arquitecto

- **«Hay que empujar ARI a todos los canales»**  
  Publicar disponibilidad, tarifas e inventario (Availability, Rates, Inventory) a OTAs, GDS y web.
- **«El look-to-book es de 1000 a 1»**  
  Por cada reserva hay miles de búsquedas: la disponibilidad se sirve desde caché, no desde el CRS.
- **«Cuidado con el overbooking»**  
  Vender más habitaciones de las que hay. Se evita con un inventario central y actualizaciones rápidas.
- **«Eso va por el channel manager»**  
  Toda la conexión con OTAs pasa por esa pieza; no se integra OTA a OTA.
- **«Mensajes OTA (OpenTravel)»**  
  Estándar XML del sector: OTA_HotelAvailRQ (buscar), OTA_HotelResNotifRQ (notificar reserva)…
- **«Paridad de tarifas»**  
  Mismo precio en todos los canales para la misma habitación y condiciones.

## Trucos

- PMS = el hotel; CRS = la cadena; channel manager = el mundo de fuera.
- ARI: Availability, Rates, Inventory. Si te lo preguntan, dilo así.
- RevPAR = ingresos por habitación disponible = ocupación × ADR.
- Los hoteles aún viven mucho en XML/SOAP (OpenTravel): no lo desprecies, ponle una capa anticorrupción.
- En reservas, la consistencia del inventario es sagrada; en búsquedas, se acepta consistencia eventual.

## Práctica

- [ ] Dibuja el C4 de contexto de una cadena: huésped, web, CRS, PMS, channel manager, OTAs, GDS, pasarela de pago, CRM.
- [ ] Diseña el flujo de una reserva desde Booking hasta el PMS del hotel con un diagrama de secuencia.
- [ ] Escribe un ADR: «Publicamos ARI por eventos en vez de por lotes nocturnos».

## Para ampliar

- <https://opentravel.org/>
- <https://www.hospitalitynet.org/>

## Cuestionario

[Cuestionario del tema 11](../cuestionarios/tema-11.md)

**Siguiente:** [Tema 12. Live de HLD: diseño de alto nivel en directo](tema-12.md)
