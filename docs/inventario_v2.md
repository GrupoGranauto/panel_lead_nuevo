# Inventario v2 · Panel del lead del NUEVO funnel

**Fuente:** Plan de implementación en Kommo r5.1 (28-nov-2026), Customer Journey aprobado, catálogo de motivos v8 y opciones de Kommo leídas el 11-dic-2026. Fuentes en `fuente/inventario/fuentes/`: `kommo_implementacion/plan_implementacion.json` (220 campos con estado), `entrega_customer_journey/cj_data.json` (etapas E1–E10 por campo) y `customer_journey/motivos/catalogo_motivos.json` (v8).

**Regla:** el panel lleva los campos del nuevo funnel. Si el campo ya existe en Kommo, se usan sus opciones reales; si es nuevo, las del plan. Los campos que el plan retira o que el nuevo funnel no usa **no** se muestran (anexos).

## Resumen

| Nivel | Qué es | Campos |
|---|---|---|
| **A · Asesor** | Lo que el EBDC captura y consulta (edición abierta) | 105 |
| **B · Sistema** | Lo que escriben el motor, los robots o la IA (solo lectura en la tarjeta) | 137 |
| Contacto | Tarjeta del contacto | 10 |
| Nativos de Kommo | Usuario resp., Venta | 2 |

Estado de los campos (A + B + contacto): **Nuevo** 157 · **Existe** 71 · **Existe · fuera del plan** 13 · **Modificar** 8 · **Nativo** 2 · **Renombrar** 1. Los bloques compuestos del plan (Sol 1/2/3, «texto + fecha», «casilla + motivo») se separan en sus campos.

## Etapas del nuevo funnel (las que elige el asesor)

Alan, 12-dic-2026: «las etapas a elegir también deben ser las del nuevo funnel». Son las del Diseño vigente 1.0 (§2.1); Gestionable es un estado, no una etapa. Los obligatorios del plan (definidos por etapa de Kommo) se trasladan a la etapa del modelo equivalente; al moverse se exigen los de la etapa y los de las que se brincan (R131). Con esto queda resuelta en el panel la decisión 23 del Manual: Perfilados sí es etapa.

| # | Etapa | Se cumple cuando | Equivale en Kommo (plan r5.1) | Obligatorios propios |
|---|---|---|---|---|
| 1 | Totales | Entra a la bandeja de Kommo (R112, R122) | Incoming leads / Oportunidades totales | — |
| 2 | Contactados | El cliente responde, aunque sea al robot (R14) | Oportunidad gestionable + Oportunidad contactada | Origen, Agencia |
| 3 | Perfilados | Perfil incompleto o completo (R19, R120) | Sin etapa en el plan (decisión 23); aquí sí es etapa | Auto, Tipo Operación |
| 4 | Asignados | El EBDC asigna a un APV, con o sin cita (R21, R97) | Oportunidad asignada + Oportunidad ACE (con cita) | Ciudad, Agencia, Método de contacto preferido, Auto, Version, Tipo Interés, APV, Fecha Asignacion, Tipo de asignación Sekoop · con cita, además: Fecha y hora de Cita, Fecha de generacion, Tipo de cita, Estatus citado · perfil completo (R120) |
| 5 | Asistidos | El cliente vino, o videollamada / domicilio (R64, R127) | Oportunidad H2H | Ciudad, Agencia, Auto, Version, Tipo Interés, APV, Fecha Asignacion, Tipo de asignación Sekoop, Asistencia - fecha del hecho, Estatus asistido |
| 6 | Solicitud | Solicitud de crédito; el contado no pasa por aquí (R6, R125) | Solicitud | Fecha solicitud, Sol 1 · Financiera, Sol 1 · Fecha ingreso |
| 7 | Autorizados | Crédito aprobado; en contado, pago o apartado validado (R1, R102) | Autorizado (nueva en el plan) | Estatus autorizado |
| 8 | Cierre | Unidad facturada (R2, R5) | Cierre | Estatus autorizado, Fecha factura, Número de Factura, VIN |
| 9 | Reportado | Salida: reportado en RCN = ganado (R5, R128) | Reportado (142) | Fecha reporte |
| 10 | Base cerrada | Salida: En espera, Descarte o Perdida con motivo (R75, R136) | Archivados (143) | Motivo de cierre |

**Reglas al elegir etapa:** no se regresa (solo el coordinador, R50); Reportado solo desde Cierre y es final (R2, R5); una base cerrada se reabre en Contactados como «Reactivado», con el motivo limpio y su etapa máxima (R87, R129); el contado no entra a Solicitud y en Autorizados exige «Contado - pago o apartado validado» (R6, R102); Descarte solo en Totales y Contactados (§2.2, R15). `[Supuesto]` Perfilados pide modelo y forma de compra, y «Sin definir» no cuenta (default H12, decisión 44). Para Asignados sin cita se exige perfil completo (R120); con cita se asigna con la marca «perfil incompleto» (default A de H4, decisión 41); en contado no se piden enganche ni plazo.

**Motivos de cierre vigentes (catálogo v8, 25):**

| Base | Motivo | En Kommo |
|---|---|---|
| Descarte | D - Nunca contestó. | conservar |
| Descarte | D - Contestó sin pedir un auto. | renombrar |
| Descarte | D - Sin medio de contacto. | conservar |
| Descarte | D - Datos equivocados. | conservar |
| Descarte | D - Spam. | conservar |
| Descarte | D - Otra área de la empresa. | conservar |
| Descarte | D - No le interesa. | conservar |
| Descarte | D - Ya compró auto. | renombrar |
| Descarte | D - Derivado a flotillas. | crear |
| Descarte | D - Duplicado unido. | crear |
| Perdida | P - Dejó de responder. | renombrar |
| Perdida | P - Desistió de la compra. | renombrar |
| Perdida | P - No aceptó la oferta. | renombrar |
| Perdida | P - Compró o se fue fuera del grupo. | renombrar |
| Perdida | P - Crédito rechazado. | renombrar |
| Perdida | P - No cumple requisitos de crédito. | renombrar |
| Perdida | P - Enganche insuficiente. | conservar |
| Perdida | P - Crédito aprobado vencido. | crear |
| Perdida | P - Factura cancelada. | conservar |
| Perdida | P - No asistió y no reagendó. | crear |
| Perdida | P - Pidió no ser contactado. | crear |
| En espera | E - Comprará en más de 3 meses. | renombrar |
| En espera | E - Espera un evento del cliente. | crear |
| En espera | E - Derivado a seminuevos. | crear |
| En espera | E - En rescate tras faltar a la cita. | renombrar |

Reservados al robot o al motor (el asesor no los elige): D - Nunca contestó. · D - Contestó sin pedir un auto. · D - Sin medio de contacto. · D - Duplicado unido. · P - Crédito aprobado vencido. · P - No asistió y no reagendó. · E - En rescate tras faltar a la cita.. Los 20 motivos viejos quedan como «(histórico)» y no se ofrecen.

## Nivel A · Asesor (edición abierta)

### Contacto y origen · 20 campos

Datos de entrada, canal y primer contacto (E1–E2).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Usuario resp. | nativo | Nativo | user | EBDC (dueño del registro, R26) | — | — | Alan Arellano · Anais Arvizu · Angel Campoy · Rosario Castro · Reyna Mendivil · Veronica Gomez · Erika Montes · Fernando Zazueta · Zulema Portillo |
| Nombre prospecto | 1895112 | Existe | texto | 134954, Auto Insights IA | — | Totales |  |
| CF Teléfono | 1895066 | Existe | número | 134954 | — | Totales |  |
| Campaña | 1882691 | Existe | texto | No definido en el plan | — | — |  |
| Lead ID | 1892485 | Existe | texto | No definido en el plan | — | — |  |
| Origen | 1866500 | Modificar | lista | DP, integración, EBDC | Contactados | Totales, Contactados | WhatsApp · Facebook · Web · Cartera · Zenvia · Fuerza Movil · Pool CAC · Kommo restablecido · Pool Sembrado · Google ADS · Tomodachi · NiCo IA · Garantia · Nissan Tiktok · Mercado Libre · Llamada · Instagram · Alta manual · Campaña · Walk-in digital · Flotilla derivada |
| Ciudad | 1854480 | Existe | lista | Auto Insights IA, bots de lada | Asignados, Asistidos | Totales, Contactados | Hermosillo · Guaymas · Nogales · Agua Prieta · Cananea · Puerto Peñasco · Caborca · Magdalena · Otra Region · Sin definir · Navojoa · Alamos · Bahia de Kino · Baviacora · Bavispe · Benjamin Hill · Empalme · Etchojoa · Guasave · Huatabampo · Imuris · Mazatan · Miguel Aleman · Mochis · Moctezuma · Nacozari · Obregon · Sahuaripa · San Blas · San Luis Rio Colorado · Santa Ana · Soyopa · Suaqui · Tepache · Tonichi · Ures · Bacobampo · Paredón colorado sonora · Esqueda · Culiacan |
| Agencia | 1865916 | Existe | lista | Auto Insights IA (no en Hermosillo), EBDC | Contactados, Asignados, Asistidos | Totales, Contactados, Asignados, Asistidos | Nissauto · Granauto · Morelos · Sicrea · Mitsubishi · Guaymas · Nogales · Agua Prieta · Cananea · Magdalena · Caborca · Puerto Peñasco · Otra Region · Sin definir · Navojoa · Seminuevo · Sicrea Niss · Sicrea Gra |
| Pipeline origen | 1895504 | Existe | lista | bots «00 - Pipeline …» (solo si vacío) | — | Totales, Contactados | Antiguo · Cerrado · Difusiones · Digital AI · Embudo IA · Exhibiciones GAA · Facebook · Gerentes · Dirección · Guardias · Oportunidad digital · Rescate · Sicop · Tomodachi · Web |
| Tipo de cliente | CA-179 | Nuevo | lista | Auto Insights IA, EBDC | — | Totales, Contactados, Cierre | Menudeo · Flotilla / corporativo |
| Canal preferido | CA-180 | Nuevo | lista | EBDC o la lectura con dirección de RB-31 [T1] | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | WhatsApp · Llamada · Correo |
| Método de contacto preferido | 1890393 | Existe | lista | EBDC | Asignados | — | Llamada · WhatsApp · Correo electrónico |
| Sin teléfono (chat social) | CA-167 | Nuevo | casilla | motor al crear el lead; el EBDC lo corrige a mano | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Contactado | 1882845 | Existe | casilla | Auto Insights IA, bots, motor, EBDC | — | Totales, Contactados, Gestionables, Perfilados, Cierre |  |
| Intentos Contacto | 1891111 | Existe | lista | RB-08, RB-09, RB-10 | — | Totales | 1 · 2 · 3 · 4 · 5 · 6 · 7 · 8 · mas de 8 |
| Contacto humano manual - fecha | CA-055 | Nuevo | fecha y hora | EBDC | — | Totales, Contactados |  |
| Contacto humano manual - canal | CA-056 | Nuevo | lista | EBDC | — | Totales | Llamada entrante · Llamada perdida · Visita · Otro |
| Llamada obligatoria (manual) | CA-059 | Nuevo | casilla | EBDC | — | Totales |  |
| Interés de compra en la llamada | CA-185 | Nuevo | lista | EBDC (obligatorio al registrar una llamada con conversación) | — | — | Sí · No |
| Medios sin revisar | CA-178 | Nuevo | casilla | motor (lo borra el EBDC al clasificar) | — | Contactados |  |

### Perfil y cotización · 14 campos

Perfil comercial (R19, R120) y momento crítico Cotizado (E3–E4).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Auto | 1866774 | Existe | lista | Auto Insights IA, EBDC | Asignados, Asistidos | Totales, Contactados, Gestionables, Perfilados | Z · Altima · Frontier · Kicks · Leaf · March · Np300 · Nv350 · Pathfinder · Sentra · Sin definir · Urvan · V-Drive · Versa · X-trail · Otras marcas · Mirage · Xpander · Montero · L200 · Outlander · Kicks E-Power · Kicks Play · Xtrail E-Power · Magnite · Kicks Play E-Power · New Sentra · New Versa · Kait · Máxima · Tiida · Frontier Hybrid |
| Version | 1882443 | Existe | lista | Auto Insights IA, EBDC | Asignados, Asistidos | Totales, Contactados, Gestionables, Perfilados | Sense · Advance · SR · Exclusive · Platinum · XE · SE · LE · DC Diesel · Pro-4x · V6 · Chasis · Pick up · Estacas · Touring · Sin definir · E-Power · Midnight · Base · Pro Phev · E-4orce Exclusive |
| Venta | nativo | Nativo | price | EBDC, Auto Insights IA (enganche, Manual §1.8) | — | — |  |
| Tipo Interés | 1854476 | Existe | lista | Auto Insights IA, EBDC | Asignados, Asistidos | Totales, Contactados, Gestionables, Perfilados | Nuevo · Seminuevo · Sin definir |
| Tipo Operación | 1854514 | Existe | lista | Auto Insights IA, EBDC (ningún bot) | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Autorizados | Credinissan · Sicrea · Banco · Contado · Sin definir · Kuna |
| Enganche | 1857626 | Existe | número | EBDC (Auto Insights IA escribe Venta/price, duplicado) | — | Perfilados |  |
| Mensualidad | 1889795 | Existe | texto | Auto Insights IA, EBDC | — | Totales, Contactados |  |
| Plazo meses | 1890483 | Existe | lista | Auto Insights IA, EBDC | — | Totales, Contactados | 12 · 24 · 32 · 48 · 60 · 72 · 6 |
| Tiempo estimado de compra | 1890493 | Existe | texto largo | Auto Insights IA, EBDC | — | Totales, Contactados, Perfilados |  |
| Seminuevo como enganche | 1895122 | Existe | casilla | Auto Insights IA (solo auto a cuenta de un nuevo) | — | Contactados |  |
| Cotizado | 1892894 | Existe | casilla | EBDC; Auto Insights IA [Alan #24] | — | Totales, Contactados, Gestionables, Perfilados, Asignados |  |
| Cotizado - fecha | CA-063 | Nuevo | fecha y hora | motor (corregible, H21) | — | Perfilados, Asignados |  |
| Cotizado - quién | CA-064 | Nuevo | lista | motor | — | Perfilados, Asignados | IA · EBDC · APV |
| Cotización respondida | CA-065 | Nuevo | casilla | motor | — | Perfilados |  |

### Asignación y cita · 12 campos

APV, cita y confirmación (E5).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| APV | 1866776 | Existe | lista | EBDC | Asignados, Asistidos | Totales, Contactados, Asignados, Asistidos | 225 opciones (las de Kommo hoy) |
| Fecha Asignacion | 1887191 | Existe | fecha | EBDC | Asignados, Asistidos | Asignados |  |
| Tipo de asignación Sekoop | 1895422 | Existe | lista | EBDC, 134964 | Asignados, Asistidos | Asignados, Asistidos | Asignado con cita · Asignado sin cita |
| Agencia de Cita | 1854490 | Existe | lista | EBDC; el motor copia de Agencia si está vacía | — | Asignados | Nissauto · Granauto · Morelos · Guaymas · Nogales · Agua Prieta · Cananea · Caborca · Puerto Peñasco · Magdalena · Mitsubishi · Navojoa |
| Fecha y hora de Cita | 1854482 | Modificar | fecha y hora | Auto Insights IA (con «sí»), EBDC | Asignados (con cita) | Asignados |  |
| Fecha de generacion | 1889259 | Modificar | fecha y hora | Auto Insights IA, 134964, EBDC | Asignados (con cita) | Asignados |  |
| Tipo de cita | 1876419 | Modificar | lista | EBDC | Asignados (con cita) | Asignados, Asistidos | Avaluo · Digital · Cita · Sin cita · Domicilio |
| Estatus citado | 1889109 | Modificar | lista | Auto Insights IA (solo programada), robots, EBDC | Asignados (con cita) | Totales, Contactados, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | Cita programada · Cita confirmada · Cliente no asiste · Cita reagendada · Cliente cancela · Cita asistida · Cliente sin cita · Asistencia declarada |
| Ubicación cita | 1857660 | Existe | lista | EBDC | — | Asignados | Nissauto https://goo.gl/maps/Cj4cESUiY8KPUAuAA · Morelos https://goo.gl/maps/QVt64Vh68B8MXitG7 · Guaymas https://goo.gl/maps/bJL6KHaowX1GrzkG8 · Cananea https://goo.gl/maps/DQxsmnnaYQenkyCJ6 · Caborca https://goo.gl/maps/g2Lg2CuKWQdaq2kL7 · Peñasco https://maps.app.goo.gl/7wPSN9aTyLwR6z7FA · Magdalena https://goo.gl/maps/ScQZzauFDAoiByfr8 · Nogales https://maps.app.goo.gl/pu5VbbgG8EmDfVN19 · Agua Prieta https://maps.app.goo.gl/uDsoxcnETkYUWJeA7 · Mitsubishi https://goo.gl/maps/kMFaPhWTkKawwRb9A · Gran Auto https://goo.gl/maps/xyWd7X3GqiFQXqma7 · Navojoa https://maps.app.goo.gl/zUd1ZFJfkvuGhHhW8 |
| APV contactó (cliente dice) | CA-076 | Nuevo | lista | RB-29 | — | Asignados | Sí · No · Sin respuesta |
| Falla interna | CA-079 | Nuevo | lista | RB-29, motor | — | Asignados, Asistidos | APV no atendió en 1 h · APV sin respuesta |
| Cita IA en revisión | CA-083 | Nuevo | casilla | motor, EBDC | — | Asignados, Asistidos |  |

### Asistencia · 9 campos

Visita y momentos críticos de piso (E6).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Asistencia - fecha del hecho | CA-121 | Nuevo | fecha y hora | EBDC | Asistidos | Asignados, Asistidos |  |
| Asignación - fecha del hecho | CA-122 | Nuevo | fecha y hora | EBDC | — | Asistidos |  |
| Estatus asistido | 1889149 | Existe | lista | EBDC | Asistidos | Asistidos, Solicitud | Asistido sin documentacion · Asistido con documentacion · Documentacion incompleta · Solicitud ingresada |
| Fecha recepcion | 1866766 | Existe | fecha y hora | EBDC | — | Asistidos |  |
| DIF - Prueba de manejo | 1890479 | Existe | casilla | EBDC | — | Asistidos |  |
| Prueba de manejo - fecha (N6) | CA-125 | Nuevo | fecha | EBDC | — | Asistidos |  |
| Unidad valúada | 1866762 | Existe | casilla | EBDC | — | Asistidos |  |
| Avalúo - fecha (N6) | CA-126 | Nuevo | fecha | EBDC | — | Asistidos |  |
| Apartado - fecha | CA-127 | Nuevo | fecha | EBDC | — | Asistidos, Autorizados |  |

### Solicitud y autorización · 18 campos

Un registro por solicitud (R125) y autorización (E7–E8).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Fecha solicitud | 1895428 | Existe | fecha | EBDC | Solicitud | Asistidos, Solicitud |  |
| Sol 1 · Financiera | CA-130 | Nuevo | lista | EBDC | Solicitud | Solicitud | Credinissan · Sicrea · Kuna · Banco · Otra |
| Sol 1 · Fecha ingreso | CA-131 | Nuevo | fecha y hora | EBDC | Solicitud | Solicitud |  |
| Sol 1 · Resultado | CA-132 | Nuevo | lista | EBDC | — | Solicitud | En trámite · Autorizada · Autorizada condicionada · Rechazada buró · Rechazada políticas / scoring · Cancelada por cliente |
| Sol 1 · Fecha resultado | CA-133 | Nuevo | fecha y hora | EBDC | — | Solicitud |  |
| Sol 2 · Financiera | CA-130 | Nuevo | lista | EBDC | — | Solicitud | Credinissan · Sicrea · Kuna · Banco · Otra |
| Sol 2 · Fecha ingreso | CA-131 | Nuevo | fecha y hora | EBDC | — | Solicitud |  |
| Sol 2 · Resultado | CA-132 | Nuevo | lista | EBDC | — | Solicitud | En trámite · Autorizada · Autorizada condicionada · Rechazada buró · Rechazada políticas / scoring · Cancelada por cliente |
| Sol 2 · Fecha resultado | CA-133 | Nuevo | fecha y hora | EBDC | — | Solicitud |  |
| Sol 3 · Financiera | CA-130 | Nuevo | lista | EBDC | — | Solicitud | Credinissan · Sicrea · Kuna · Banco · Otra |
| Sol 3 · Fecha ingreso | CA-131 | Nuevo | fecha y hora | EBDC | — | Solicitud |  |
| Sol 3 · Resultado | CA-132 | Nuevo | lista | EBDC | — | Solicitud | En trámite · Autorizada · Autorizada condicionada · Rechazada buró · Rechazada políticas / scoring · Cancelada por cliente |
| Sol 3 · Fecha resultado | CA-133 | Nuevo | fecha y hora | EBDC | — | Solicitud |  |
| Estatus autorizado | 1889297 | Modificar | lista | EBDC | Autorizados, Cierre | Autorizados, Cierre | Autorizado no formalizado · Autorizado condicionado · Operacion cancelada · Facturado · Rechazado por Buro · Incompleto · Pendiente de Biometricos · Contado - pago o apartado validado |
| Fecha autorización | CA-138 | Nuevo | fecha y hora | EBDC | — | Contactados, Autorizados, Cierre |  |
| Espera unidad | CA-139 | Nuevo | casilla | EBDC | — | Solicitud, Autorizados |  |
| Fecha estimada de unidad | CA-140 | Nuevo | fecha | EBDC | — | Autorizados |  |
| Comprobante de pago o apartado adjunto | CA-141 | Nuevo | casilla | EBDC | — | Autorizados |  |

### Cierre y venta · 8 campos

Facturación, reporte en RCN y Seekop (E9–E10).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Fecha factura | 1876421 | Existe | fecha | EBDC | Cierre | Autorizados, Cierre |  |
| Número de Factura | 1854508 | Existe | texto | EBDC | Cierre | Cierre |  |
| VIN | 1866768 | Existe | texto | EBDC | Cierre | Cierre, Reportado |  |
| Fecha reporte | 1863074 | Existe | fecha | EBDC | Reportado | Reportado |  |
| Venta relacionada (lead) (N7) | CA-150 | Nuevo | número | EBDC | — | Cierre |  |
| Venta relacionada - tipo (N7) | CA-151 | Nuevo | lista | EBDC | — | Cierre | Otro titular · Otra agencia del grupo |
| ID Seekop vigente | CA-146 | Nuevo | texto | EBDC, persona de Seekop | — | Asignados, Cierre |  |
| Origen Seekop | CA-148 | Nuevo | casilla | importación / persona de Seekop | — | Asignados, Cierre |  |

### Base cerrada y candado · 11 campos

Motivo, En espera, pausas y candado (R75, R136, R138).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Motivo de cierre | 1893368 | Modificar | lista | EBDC, motor | Base cerrada | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | D - Nunca contestó. · D - Contestó sin pedir un auto. · D - Sin medio de contacto. · D - Datos equivocados. · D - Spam. · D - Otra área de la empresa. · D - No le interesa. · D - Ya compró auto. · D - Derivado a flotillas. · D - Duplicado unido. · P - Dejó de responder. · P - Desistió de la compra. · P - No aceptó la oferta. · P - Compró o se fue fuera del grupo. · P - Crédito rechazado. · P - No cumple requisitos de crédito. · P - Enganche insuficiente. · P - Crédito aprobado vencido. · P - Factura cancelada. · P - No asistió y no reagendó. · P - Pidió no ser contactado. · E - Comprará en más de 3 meses. · E - Espera un evento del cliente. · E - Derivado a seminuevos. · E - En rescate tras faltar a la cita. |
| Solicitar candado | CA-042 | Nuevo | casilla | EBDC | — | Contactados |  |
| En espera de | CA-090 | Nuevo | texto | EBDC | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Retomar el | CA-091 | Nuevo | fecha y hora | EBDC, RB-38, motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Pausa pedida por el cliente | CA-182 | Nuevo | casilla | RB-31 o el EBDC | — | — |  |
| Robots en pausa | CA-189 | Nuevo | casilla | Bot «00 - Pausa pedida» (IA, regex o EBDC), motor (J-15 walk-in, J-11 asesor de baja, J-16 retroceso); la quita el motor por regla o el EBDC | — | — |  |
| Detener promociones | 1893356 | Existe | casilla | difusiones, robots de marketing, motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Derivado escribió: decisión | CA-198 | Nuevo | lista | Motor (Pendiente) y EBDC (decisión) | — | — | Pendiente · Mismo asunto · Auto nuevo para sí |
| Solicitar lead hijo | CA-161 | Nuevo | casilla | EBDC | — | Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Anular movimiento | CA-152 | Nuevo | casilla | coordinador (lo valida el motor) | — | Reportado |  |
| Anular movimiento - motivo | CA-152 | Nuevo | texto | coordinador (lo valida el motor) | — | Reportado |  |

### Salesforce LMS · 13 campos

Integración con Salesforce LMS de Nissan.

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Datos correctos | 1897672 | Existe · fuera del plan | casilla | EBDC / integración Salesforce | — | — |  |
| Id Salesforce | 1897674 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Nombre completo | 1897676 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Celular | 1897678 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Aviso de privacidad | 1897682 | Existe · fuera del plan | casilla | EBDC / integración Salesforce | — | — |  |
| Tipo de lead SF | 1897684 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Origen SF | 1897686 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Agencia SF | 1897688 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Auto de interes SF | 1897690 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Codigo Postal | 1897698 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Correo | 1897700 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |
| Estado SF | 1897694 | Existe · fuera del plan | lista | EBDC / integración Salesforce | — | — | Enviado · Rechazado · Ya existía · Bloqueado · Error temporal |
| Seguimiento | 1897696 | Existe · fuera del plan | texto | EBDC / integración Salesforce | — | — |  |

## Nivel B · Sistema (solo lectura: motor, robots, IA)

### Embudo y estado · 27 campos

Etapa máxima, gestionable y fechas por etapa.

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Etapa máxima | CA-043 | Nuevo | número | RB-25, motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Fecha etapa máxima | CA-044 | Nuevo | fecha y hora | RB-25, motor | — | Totales, Contactados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Etapas en bloque | CA-045 | Nuevo | casilla | RB-25, motor | — | Totales, Contactados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Lead Gestionable | 1897568 | Existe | lista | motor | — | Totales, Contactados, Gestionables, Perfilados | Por definir · Sí · No |
| Fecha Lead Gestionable | 1897570 | Existe | fecha y hora | motor | — | Totales, Contactados, Gestionables, Perfilados |  |
| Evidencia Lead Gestionable | 1897572 | Existe | texto largo | motor | — | Totales, Contactados, Gestionables, Perfilados |  |
| Quién definió Lead Gestionable | 1897574 | Modificar | lista | motor | — | Totales, Contactados, Gestionables, Perfilados | IA en chat · IA con la llamada · Automatización · EBDC |
| Proceso comercial iniciado | CA-184 | Nuevo | casilla | RB-24: chat con la IA o el EBDC, texto libre del formulario, CA-185 = Sí, datos de compra capturados en la conversación, cotización o cita aceptada | — | — |  |
| Perfil comercial (R120) | CA-074 | Nuevo | lista | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados | Incompleto · Completo |
| Subestatus base cerrada | CA-092 | Nuevo | lista | RB-74 | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | En espera · Perdida · Descarte · No cuenta |
| No contactar (candado) | CA-041 | Nuevo | casilla | motor, RB-31 | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Lead activo | 1892683 | Existe | casilla | DP, RB-73 | — | Totales, Contactados, Asignados, Reportado |  |
| Pipeline actual | 1895506 | Existe | lista | motor | — | Totales, Contactados | Antiguo · Cerrado · Difusiones · Digital AI · Embudo IA · Exhibiciones GAA · Facebook · Gerentes · Dirección · Guardias · Oportunidad digital · Rescate · Sicop · Tomodachi · Web |
| Origen del movimiento | CA-113 | Nuevo | lista | motor | — | Asignados | Humano · Robot · Auto Insights IA · Motor |
| Fuera de zona | CA-046 | Nuevo | casilla | RB-36 | — | Contactados |  |
| Origen del modelo | CA-183 | Nuevo | lista | RB-24 al llenarse Auto o Version | — | — | Formulario · Anuncio · Cliente · EBDC |
| Modelo original | CA-170 | Nuevo | lista | motor (copia CA-011 la primera vez que tiene valor) | — | Totales, Contactados | Z · Altima · Frontier · Kicks · Leaf · March · Np300 · Nv350 · Pathfinder · Sentra · Sin definir · Urvan · V-Drive · Versa · X-trail · Otras marcas · Mirage · Xpander · Montero · L200 · Outlander · Kicks E-Power · Kicks Play · Xtrail E-Power · Magnite · Kicks Play E-Power · New Sentra · New Versa · Kait · Máxima · Tiida · Frontier Hybrid |
| Cambios de modelo | CA-171 | Nuevo | número | motor | — | Totales, Contactados |  |
| Fecha Op total | 1895406 | Existe | fecha | 134934 | — | — |  |
| Fecha asignada | 1895408 | Existe | fecha | DP (solo si vacías, §5.2) | — | Totales, Contactados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Fecha ACE | 1895410 | Existe | fecha | DP (solo si vacía, §5.2) | — | Asignados |  |
| Fecha H2H | 1895412 | Existe | fecha | DP (solo si vacía, §5.2) | — | Asistidos |  |
| Fecha solicitud (etapa) | 1895414 | Existe | fecha | DP (solo si vacía, §5.2) | — | Solicitud |  |
| Fecha autorizado (etapa) | CA-186 | Nuevo | fecha | Salesbot «00 - Fecha autorizado» | — | — |  |
| Fecha cierre (etapa) | 1895416 | Existe | fecha | DP (solo si vacía, §5.2) | — | Cierre |  |
| Fecha reportada | 1895418 | Existe | fecha | RB-72 | — | Contactados, Asignados, Reportado |  |
| Fecha archivado | 1895420 | Existe | fecha | 134952 (corregido) | — | — |  |

### Primer contacto y llamadas · 36 campos

Reloj C1b, intentos del robot y llamadas (CloudTalk).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Reloj 1C - inicio hábil | CA-047 | Nuevo | fecha y hora | motor | — | Totales, Contactados |  |
| Promesa IA - fecha | CA-048 | Nuevo | fecha y hora | motor | — | Totales, Contactados |  |
| 1er contacto humano - fecha | CA-049 | Nuevo | fecha y hora | motor | — | Totales, Contactados |  |
| 1er contacto humano - canal | CA-050 | Nuevo | lista | motor | — | Totales, Contactados | Llamada · Chat · Manual |
| 1er contacto humano - usuario | CA-051 | Nuevo | texto | motor | — | Totales, Contactados |  |
| Min hábiles a 1er contacto | CA-052 | Nuevo | número | motor | — | Totales, Contactados |  |
| Min hábiles promesa → contacto | CA-053 | Nuevo | número | motor | — | Totales, Contactados |  |
| Alerta 1C | CA-054 | Nuevo | lista | motor | — | Totales, Contactados | Ninguna · EBDC · Coordinador |
| Llamada obligatoria - fecha | CA-057 | Nuevo | fecha y hora | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Llamada obligatoria - resultado | CA-058 | Nuevo | lista | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | Conversación · Sin conexión · No disponible · Ocupado · Sin dato |
| Intento C1b programado | CA-095 | Nuevo | lista | motor, RB-08, RB-09, RB-10 | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | I1-M · I1-T · I1-N · I2-M · I2-T · I2-N · I3-M · I3-T · I3-N · Enviado 1 · Enviado 2 · Enviado 3 |
| Intento C1b - fechas programadas | CA-096 | Nuevo | texto largo | motor | — | Totales |  |
| Descarte robot | CA-060 | Nuevo | lista | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | Vacío · Listo: nunca contestó · Listo: sin WhatsApp · Listo: sin respuesta tras contacto · Bloqueado: falta llamada |
| Bienvenida - envío fallido | CA-061 | Nuevo | casilla | 134662 | — | Totales |  |
| Sin WhatsApp confirmado | CA-062 | Nuevo | casilla | motor, bots | — | Totales, Contactados, Perfilados |  |
| IA respondió al primer mensaje | CA-196 | Nuevo | casilla | Motor (J-08) | — | — |  |
| 1er intento llamada - fecha | 1897526 | Existe | fecha y hora | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - resultado | 1897528 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - duración (s) | 1897530 | Existe | número | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - sentido | 1897532 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - agente | 1897534 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - línea | 1897536 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - etiqueta | 1897538 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - espera (s) | 1897540 | Existe | número | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - grabación | 1897542 | Existe | liga | Motor (J-24) desde `call.ended` | — | — |  |
| 1er intento llamada - id CloudTalk | 1897544 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| Min. a 1er intento de llamada | 1897546 | Existe | número | Motor (J-24) desde `call.ended` | — | — |  |
| 1er contacto telefónico - fecha | 1897548 | Existe | fecha y hora | Motor (J-24) desde `call.ended` | — | — |  |
| Min. a 1er contacto telefónico | 1897550 | Existe | número | Motor (J-24) desde `call.ended` | — | — |  |
| Última llamada - fecha | 1897552 | Existe | fecha y hora | Motor (J-24) desde `call.ended` | — | — |  |
| Última llamada - resultado | 1897554 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| Última llamada - etiqueta | 1897556 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| Última llamada - agente | 1897558 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| Última llamada - línea | 1897560 | Existe | texto | Motor (J-24) desde `call.ended` | — | — |  |
| Total llamadas | 1897562 | Existe | número | Motor (J-24) desde `call.ended` | — | — |  |
| Llamadas contestadas | 1897564 | Existe | número | Motor (J-24) desde `call.ended` | — | — |  |

### APV y cita (sistema) · 23 campos

Asignación real, nota del APV y confirmaciones.

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Asignación real - fecha | CA-075 | Nuevo | fecha y hora | motor | — | Asignados |  |
| APV de la asignación vigente | CA-080 | Nuevo | texto | motor | — | Asignados |  |
| Nota APV - resultado | CA-077 | Nuevo | lista | motor | — | Asignados, Asistidos | Contactado-cita · Contactado-sin cita · Cliente no contesta · No lo he contactado · Cotización enviada · Asistió · No asistió · Firmó solicitud · Apartó o pagó · Reagendó |
| Nota APV - fecha | CA-078 | Nuevo | fecha y hora | motor | — | Asignados, Asistidos |  |
| Conflicto APV/cliente | CA-128 | Nuevo | lista | motor | — | Asignados, Asistidos | Ninguno · Cliente sí–APV no · Cliente no–APV sí · Resuelto |
| Primer contacto APV - fecha | CA-129 | Nuevo | fecha y hora | motor | — | Asignados, Asistidos |  |
| Primer contacto APV - fuente | CA-129 | Nuevo | lista | motor | — | Asignados, Asistidos | Cliente · Formulario APV · Visita |
| Solicitud APV - estado | CA-163 | Nuevo | lista | motor, robots | — | Asignados, Asistidos | Pendiente · Enviada · Respondida · Vencida · Error · Cancelada |
| Solicitud APV - cliente | CA-164 | Nuevo | texto | motor | — | Asignados, Asistidos |  |
| Solicitud APV - liga | CA-165 | Nuevo | liga | motor | — | Asignados, Asistidos |  |
| Solicitud APV - lead OD | CA-166 | Nuevo | número | motor | — | Asignados, Asistidos |  |
| Solicitud APV - APV | CA-166 | Nuevo | texto | motor | — | Asignados, Asistidos |  |
| Agendar cita en Calendar APV | 1895392 | Existe | casilla | GO 134840 | — | Asignados |  |
| Modo confirmación | CA-081 | Nuevo | lista | motor | — | Asignados | 24h · 2h · Inmediata |
| Cita fuera de horario de agencia | CA-082 | Nuevo | casilla | motor | — | Asignados |  |
| Cita generada - quién | CA-097 | Nuevo | lista | motor | — | Asignados | IA · EBDC · APV |
| Reagendas | CA-114 | Nuevo | número | motor | — | Contactados, Asignados |  |
| Reagendó - fecha | CA-115 | Nuevo | fecha y hora | motor | — | Asignados |  |
| Cita confirmada - fecha | CA-116 | Nuevo | fecha y hora | motor | — | Asignados |  |
| ID evento Calendar | CA-117 | Nuevo | texto | motor | — | Asignados |  |
| Cambio de cita solicitado | CA-118 | Nuevo | casilla | robots | — | Asignados |  |
| Cierre agencia hoy | CA-119 | Nuevo | texto | motor | — | Asignados |  |
| Quiere ir hoy | CA-120 | Nuevo | casilla | robots | — | Contactados, Asignados, Asistidos, Solicitud, Autorizados |  |

### Asistencia, solicitud y plazos · 10 campos

SNV, solicitudes, plazos y contado.

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| SNV | CA-123 | Nuevo | lista | motor | — | Asistidos, Solicitud | Pendiente · Contactado · No aplica |
| SNV - fecha | CA-124 | Nuevo | fecha y hora | motor | — | Asistidos |  |
| Seguimiento cotización - toques | CA-066 | Nuevo | número | RB-27 | — | Perfilados |  |
| Núm. solicitudes | CA-134 | Nuevo | número | motor | — | Solicitud |  |
| Vence plazo etapa | CA-135 | Nuevo | fecha y hora | motor | — | Solicitud |  |
| Aviso plazo | CA-136 | Nuevo | fecha y hora | motor | — | Solicitud |  |
| Prórrogas de Solicitud (N15) | CA-137 | Nuevo | número | motor | — | Solicitud |  |
| Alternativa de crédito ofrecida (N13) | CA-162 | Nuevo | lista | RB-64 | — | Solicitud | Sí · No · Sin respuesta |
| Autorizado contado - fecha | CA-142 | Nuevo | fecha y hora | motor | — | Autorizados |  |
| Cambio de operación | CA-143 | Nuevo | lista | motor | — | Autorizados | Contado→Crédito · Crédito→Contado |

### Crédito, venta y Seekop · 12 campos

Crédito del EBDC (C11), Seekop (C14) y Meta.

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| EBDC crédito asignación | CA-084 | Nuevo | texto | motor | — | Asignados, Asistidos, Reportado |  |
| EBDC crédito cita asistida | CA-144 | Nuevo | texto | motor | — | Asignados, Asistidos, Reportado |  |
| Crédito - camino | CA-085 | Nuevo | lista | motor | — | Asignados, Asistidos, Reportado | Asignado · Walk-in · Suplencia (titular) · Recalculado por anulación · Corregido |
| Titular EBDC | CA-086 | Nuevo | texto | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre, Reportado |  |
| Cobertura hasta | CA-087 | Nuevo | fecha | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Alta Seekop - fecha | CA-088 | Nuevo | fecha y hora | motor (al capturarse el ID Seekop) | — | Asignados, Cierre |  |
| Datos Seekop OK (hoy «Perfil completo Seekop») | 1895065 | Renombrar | casilla | nadie hasta el mapa (prueba 12) | — | Asignados, Cierre |  |
| Datos Seekop validados (motor) | CA-145 | Nuevo | casilla | motor | — | Asignados, Cierre |  |
| IDs Seekop (historial) | CA-147 | Nuevo | texto largo | motor | — | Asignados, Asistidos, Cierre |  |
| Conciliación - estado | CA-149 | Nuevo | lista | motor | — | Asignados, Cierre | OK · Fuga 1 · Fuga 2 · Fuga 3 · Fuga 4 · En revisión |
| Purchase enviado - fecha | CA-172 | Nuevo | fecha y hora | motor | — | Reportado |  |
| Purchase enviado (marca) | CA-187 | Nuevo | casilla | Motor | — | — |  |

### Duplicados y reingresos · 9 campos

Unión por teléfono, reaperturas y lead hijo (C12).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Revisión duplicado | CA-067 | Nuevo | lista | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | Pendiente · Nuevo · Unido · Reabierto · Hijo |
| Lead unido a | CA-068 | Nuevo | número | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Fuentes de reingreso | CA-069 | Nuevo | texto largo | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Núm. reingresos | CA-070 | Nuevo | número | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Núm. reaperturas | CA-071 | Nuevo | número | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Reactivado | CA-072 | Nuevo | casilla | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Fecha reactivación | CA-073 | Nuevo | fecha y hora | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Es lead hijo | CA-168 | Nuevo | casilla | RB-88 | — | Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Lead padre | CA-169 | Nuevo | número | RB-88 | — | Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |

### Base cerrada y campañas · 12 campos

Toques del robot, campañas, derivación y pausas.

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Próximo toque robot | CA-153 | Nuevo | fecha y hora | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Toques base cerrada | CA-154 | Nuevo | número | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Contacto con lead abierto | CA-155 | Nuevo | casilla | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Canal muerto | CA-156 | Nuevo | casilla | robots, motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Última campaña | CA-157 | Nuevo | texto | robots | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Última campaña - fecha | CA-157 | Nuevo | fecha y hora | robots | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Respuesta campaña (también retoma) | CA-158 | Nuevo | lista | robots | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | Me interesa · Más adelante · Detener · Texto libre |
| Grupo campaña | CA-159 | Nuevo | lista | motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre | Tratado · Control |
| Reintentos 131049 | CA-160 | Nuevo | número | robots, motor | — | Totales, Contactados, Gestionables, Perfilados, Asignados, Asistidos, Solicitud, Autorizados, Cierre |  |
| Derivado a seminuevos - fecha | CA-089 | Nuevo | fecha | RB-38 | — | Contactados |  |
| Derivado a seminuevos - vía | CA-173 | Nuevo | lista | RB-38 | — | Contactados | Correo · WhatsApp interno |
| Motivo de la pausa | CA-197 | Nuevo | lista | Quien pone CA-189 | — | — | Pausa pedida · Duda de candado · Walk-in · Asesor de baja · Retroceso |

### Mensajería y control de robots · 8 campos

Números de WhatsApp, ventana de 24 h y cola de bots (C4, C6).

| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |
|---|---|---|---|---|---|---|---|
| Número de la conversación activa | CA-093 | Nuevo | lista | motor | — | Totales, Contactados, Asignados | 23042960 · 23042956 |
| Conversaciones abiertas en 2 números | CA-094 | Nuevo | casilla | motor | — | Totales, Contactados |  |
| Última entrante 23042960 | CA-190 | Nuevo | fecha y hora | Motor (J-22) | — | — |  |
| Última entrante 23042956 | CA-191 | Nuevo | fecha y hora | Motor (J-22) | — | — |  |
| Ventana abierta en el número activo | CA-192 | Nuevo | casilla | Motor (J-22, cada 5 min) | — | — |  |
| Bot en espera (prioridad) | CA-193 | Nuevo | lista | Cada bot que espera (al entrar y al salir) y el motor (J-20, limpieza) | — | — | 1 Candado · 2 Confirmación de cita · 3 ¿Ya te contactó? · 4 Solicitud · 5 Retoma · 6 Campaña |
| Acción pendiente del motor | CA-194 | Nuevo | texto | Motor (J-20) solo en el plan B de bots/run | — | — |  |
| Fallos 131026 | CA-195 | Nuevo | número | Motor (J-22) | — | — |  |

## Tarjeta de contacto

| Campo | Kommo | Estado | Edición | Opciones |
|---|---|---|---|---|
| Nombre | nativo | Existe | Asesor | — |
| Teléfono | 1111462 | Existe | Asesor |  |
| Suscripción de marketing | 1896320 | Existe | Asesor | Suscrito · Desuscrito |
| No contactar (candado) | CA-037 | Nuevo | Sistema |  |
| Fecha no contactar | CA-038 | Nuevo | Sistema |  |
| Origen no contactar | CA-039 | Nuevo | Sistema | Chat · Llamada · Palabra clave · EBDC · Coordinador · Auto Insights IA |
| Consentimiento recontacto - texto | CA-040 | Nuevo | Asesor |  |
| Consentimiento recontacto - fecha | CA-040 | Nuevo | Asesor |  |
| Consentimiento: candado solo de este lead | CA-040 | Nuevo | Asesor |  |
| Re-suscripción - evidencia | CA-181 | Nuevo | Asesor |  |
| Re-suscripción - fecha | CA-181 | Nuevo | Asesor |  |

## Notas de opciones

- **Auto (1866774) y Modelo original (CA-170):** el plan dice «32 modelos Nissan», pero la lista real de Kommo (que es la que se usa) trae 32 opciones que incluyen modelos Mitsubishi (Mirage, Xpander, Montero, L200, Outlander) y «Otras marcas». Diferencia a confirmar con Alan.
- **Campaña (1882691) y Lead ID (1892485):** el plan no dice quién los escribe; se conservan porque el plan retira sus duplicados (1892487 y 1892914). Edición: la de Kommo hoy.
- **Salesforce LMS (13 campos):** no está en el plan (se creó después); se incluye porque Alan pidió los campos totales.

## Anexo 1 · Campos que el plan retira (no se muestran)

| Ref | Campo | Por qué |
|---|---|---|
| 1895400 | AIS | Reemplazado por CA-043 «Etapa máxima» (C9); apagar sus 9 disparadores |
| 1889301 | AI_score | Congelar (C9); apagar sus escrituras en Digital AI (archivado) |
| 1889881 | Motivo_Cierre | Duplica 1893368 (fuente única del motivo, C16) |
| 1892914 | Lead ID (grupo Data) | Duplica 1892485 «Lead ID» |
| 1892487 | Campaña (segundo) | Duplica 1882691 «Campaña» |
| 1890481 | Tipo de asignación | Duplica 1895422 «Tipo de asignación Sekoop» (obligatorio en Asignada) |
| 1894552 | Fecha asignacionv | Duplica 1887191 «Fecha Asignacion» y 1895408 «Fecha asignada» |
| 1890489 | Seminuevo para dejar como enganche | Duplica 1895122 «Seminuevo como enganche» |
| 1889797 | Fecha Ingreso Solicitud | Texto; lo reemplazan Sol 1/2/3 · Fecha ingreso (CA-131) y 1895428 |
| 1895124 | Enganche Sekoop | Duplica 1857626 «Enganche» |
| 1895126 | Mensualidad Sekoop | Duplica 1889795 «Mensualidad» |
| 1895118 | Estimado de compra | Duplica 1890493 «Tiempo estimado de compra» |
| 1894050 | Próxima cita | Duplica 1854482 «Fecha y hora de Cita» |
| 1891943 | DIF - Hora Cita | Duplica 1854482 |
| 1891945 | DIF - Fecha | Duplica 1854482 |
| 1892499 | AI_cierre | Del embudo Digital AI archivado |
| 1890511 | AI_cliente_citado | Lo reemplaza ET-04 «IA Citado» |
| 1895114 | WhatsApp (número) | Duplica 1895066 «CF Telefono» |
| 1889587 | Asignado | Lo reemplazan CA-025 y CA-076 |

## Anexo 2 · Campos de Kommo hoy que el nuevo funnel no usa (no se muestran)

El plan solo cataloga los campos que alguna pieza del flujo usa. Estos existen en Kommo pero ninguna pieza del nuevo funnel los lee ni los escribe:

- **Principal** (5): BDC prmer contacto · Barrido · Lada · Auto Avaluo · Fecha ingreso
- **Formulario** (13): Tiempo de compra (formulario) · Enganche (formulario) · M_Me interesa · M_Tiempo estimado de compra · M_Selecciona tu estado · M_Selecciona tu ciudad · M_Tipo de vehiculo · M_Autos · M_Crossovers y SUVs · M_Pick-Ups y Comerciales · M_e-POWER · M_Full name · M_Inbox URL
- **Perfilamiento** (5): En Seekop · Oferta elegida · Horario de preferencia para ser contactado · Preferencia de atencion · Resumen
- **Operacion** (2): Nombre en la Factura · VIN Recepcion
- **Data** (29): Responsable reportado · Base compartida · Asignado gerencia · Corregido · Shop · Line origen · Coordinacion · Ejecutivo asignado · Lead rescatado · APV Original · Primer asignacion · EBDC Origen · Peso digital · Comisiona · Fecha_Nissan · API UTM Source · API UTM Medium · API UTM Campaign · API UTM Content · API UTM Term · Facebook Click ID · campaña_codigo · mensaje_procesado · primer_mensaje · Fecha gestionado · Fecha contactado · Difusion · Participacion · GGA
- **Sekoop** (3): Fecha estimada de compra · Lead score · Clasificacion lead
- **Lead Gestionable (API)** (1): Ejecutivo que llamó (id de usuario)

> El grupo **Salesforce** (13 campos) se creó en Kommo después del plan (28-nov). Se incluye en el panel (nivel A, pestaña «Salesforce LMS», marcado «fuera del plan») porque Alan pidió los campos totales el 11-dic; queda pendiente su confirmación.