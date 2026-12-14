---
proyecto: "Panel del lead · nuevo funnel (v2)"
fecha: 2026-12-11
estado: entregado
puntuacion_final: 94
tags: [gaunt, entrega]
---

# Entrega final · Panel del lead del nuevo funnel

**Producto:** artefacto privado «Panel del lead · nuevo funnel» (https://claude.ai/artifact/VoBtu2pQoSBhEbj1gCDsS9), versión 1797092482-4bb6 (12-dic-2026). Reemplaza a la versión con los campos de Kommo de hoy, que sigue en el historial del artefacto. Identidad AI DS con switch a Gran Auto y tema claro/oscuro.

## Qué contiene
- **Campos:** los del nuevo funnel según el plan de implementación en Kommo r5.1. Si el campo ya existe en Kommo, usa sus opciones reales; si es nuevo, las del plan.
  - **A · Asesor (105 campos, 8 pestañas):** Contacto y origen, Perfil y cotización, Asignación y cita, Asistencia, Solicitud y autorización, Cierre y venta, Base cerrada y candado, Salesforce LMS (fuera del plan, incluida por «campos totales»).
  - **B · Sistema (137 campos, 8 pestañas, solo lectura):** Embudo y estado, Primer contacto y llamadas, APV y cita, Asistencia/solicitud/plazos, Crédito/venta/Seekop, Duplicados y reingresos, Base cerrada y campañas, Mensajería y control de robots.
  - **Tarjeta de contacto:** 10 campos.
- **Marca por campo:** Existe, Modificar, Nuevo, Renombrar, Nativo o Fuera del plan. La franja «detalle» al pie dice quién escribe el campo y qué cambia.
- **Herramientas:** selector A/B, buscador que ignora acentos y filtros (Existen, Nuevos, Cambian, Obligatorios de la etapa).
- **Etapas (cambio del 12-dic):** las del nuevo funnel: 1 Totales · 2 Contactados · 3 Perfilados · 4 Asignados · 5 Asistidos · 6 Solicitud · 7 Autorizados · 8 Cierre, con las salidas Reportado y Base cerrada. Gestionable es un estado.
  - **Obligatorios:** los del plan, trasladados a su etapa del modelo y acumulados al brincar (R131). Sin cita, Asignados exige perfil completo (R120).
  - **Reglas:** no se regresa de etapa (R50); Reportado solo desde Cierre (R2, R5); la base cerrada se reabre en Contactados (R87, R129); el contado no entra a Solicitud y requiere el estatus de contado (R6, R102); Descarte solo antes del proceso comercial (§2.2, R136).
  - **Encabezado:** muestra la barra de 8 etapas, la Etapa máxima, Gestionable, Perfil, Candado y Base cerrada.
- **Archivo:** 18 motivos del catálogo v8 (los 25 vigentes menos los 7 reservados al motor). «En espera» exige «En espera de» y «Retomar el» futuro (9:00 por defecto).
- **Motor simulado:** al guardar, actualiza la Etapa máxima, el subestatus, Gestionable y Reactivado; queda en el historial.

## Evidencias
- 91/91 pruebas automáticas, con verificaciones independientes contra plan_implementacion.json, las opciones de Kommo y el catálogo de motivos.
- Cubren: presencia y nivel de los 201 campos vigentes, opciones, obligatorios por etapa, foco y teclado, fechas en es-MX y en-US, contraste ≥ 4.5:1 en las 4 combinaciones, móvil 320–390 px, XSS y consola limpia.
- El árbitro reprodujo las pruebas en copias aisladas y corrió las suyas en cada iteración.

## Iteraciones
| # | Puntuación | Críticos | Principales correcciones |
|---|---|---|---|
| 1 | 75 | 0 | Opciones con paréntesis, fechas del contacto, candado en B, R138, Campaña/Lead ID, pruebas no independientes |
| 2 | 85 | 0 | «Retomar el» por el calendario, casilla del contacto, información accesible por teclado |
| 3 | 90 | 0 | Aprobado |
| 3b | 94 | 0 | Mini-ciclo: pie fijo con detalle sin tapar campos, Sí/No en el historial, ayuda en la tarjeta de contacto |
| E1 | 75 | 1 | Etapas del nuevo funnel: Reportado desde cualquier etapa (crítico), contado en Solicitud, «Sin definir», H4 |
| E2 | 86 | 0 | Contado en Solicitud por otro camino, Descarte tras reabrir |
| E3 | 94 | 0 | Aprobado; después se agregó el ejemplo 2 (camino del Descarte), con prueba |

Después del mini-ciclo se corrigió el menor V-23: la franja de detalle pasó a 3 líneas con desplazamiento interno, para leerse completa en el móvil. Está verificado con pruebas, pero el árbitro no lo volvió a revisar.

## Limitaciones y decisiones pendientes de Alan
1. **Salesforce LMS:** confirmar si forma parte del nuevo funnel. Hoy aparece incluido y marcado «fuera del plan».
2. **Supuestos tomados de los defaults del Manual:** Perfilados pide modelo y forma de compra (H12); con cita se asigna con perfil incompleto (H4, default A); en contado no se piden enganche ni plazo. La decisión 23 quedó resuelta por Alan: Perfilados es etapa. Desviación declarada de C9: la Etapa máxima sube a 3 al entrar a Perfilados, aunque el perfil esté incompleto.
3. **Auto y Modelo original:** el plan dice «32 modelos Nissan», pero la lista de Kommo incluye Mitsubishi y «Otras marcas».
4. **Detalle menor (V-24):** si se da clic en un campo que ya está medio tapado por el pie, quedan ~13 px debajo hasta escribir. Cumple WCAG 2.4.11.
5. **Nombres reales de empleados:** el artefacto incluye los nombres de APV y EBDC como opciones de lista; conviene mantenerlo privado o dentro del equipo BDC.
