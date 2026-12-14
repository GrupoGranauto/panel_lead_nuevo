---
proyecto: "Panel del lead · nuevo funnel (v2)"
fecha_inicio: 2026-12-11
estado: entregado
puntuacion_final: 94
iteraciones: 3 + E3
tags: [gaunt, brief]
---

# Panel del lead · nuevo funnel · Brief GAUNT v2

Ampliación de alcance del proyecto «Panel del lead Kommo» (v1 aprobado con 97/100, pero sobre los campos de Kommo de hoy). Alan, 11-dic-2026: «los campos del artefacto no deben ser los mismos que en Kommo, deben ser los que se utilizarán en el nuevo funnel». Plan aprobado por Alan; punto 1: «con el apartado A y B, todo bien segmentado y organizado».

## 1. Objetivo
**Quiero desarrollar:** el panel interactivo del lead tal como lo verá el asesor en el **nuevo funnel** de Ventas Digitales.
**Resultado esperado:** nueva versión del artefacto «Panel del lead · Kommo», con identidad AI DS, switch a Gran Auto y tema claro u oscuro.
**Destinatarios:** Alan y el equipo BDC, para validar el diseño del funnel en Kommo antes de implementarlo.

**Alcance**
- Incluye:
  - Encabezado con las **etapas del nuevo funnel** (1 Totales … 8 Cierre, más las salidas Reportado y Base cerrada) y la «Etapa máxima» del modelo.
  - Indicadores de Gestionable, Perfil comercial, Candado y Base cerrada.
  - Nivel **A · Asesor**: 8 pestañas editables (105 campos), incluida «Salesforce LMS».
  - Nivel **B · Sistema**: 8 pestañas de solo lectura (137 campos).
  - Tarjeta de contacto, Guardar/Cancelar, obligatorios por etapa del plan, archivo con los 25 motivos v8 (sin los reservados al motor) e historial.
  - Marca por campo: Existe / Modificar / Nuevo / Renombrar.
- No incluye: campos retirados ni los que el nuevo funnel no usa (anexos del inventario), el chat, los widgets, los bots, ni escribir en Kommo.

**Restricciones:** las de v1 (solo lectura en Kommo, cliente ficticio, logos oficiales, nunca el nombre del proveedor de IA (siempre «Auto Insights IA»)). Además:
- Cada campo debe tener su fuente en la base de conocimiento.
- Las opciones de los campos que ya existen salen de Kommo; las de los nuevos, del plan.

**Supuestos** (defaults de la base, pendientes de que Alan los confirme)
- Decisión 23 resuelta por Alan (12-dic): Perfilados **sí** es etapa en el panel, y las etapas usan los nombres del nuevo funnel. Las equivalencias con Kommo están en el inventario.
- Desviación declarada de C9: el Manual escribe la Etapa máxima 3 solo con Perfil comercial = Completo, porque Perfilados no era etapa. Aquí sí es etapa y cuenta incompleta (R120), así que la Etapa máxima sube a 3 al entrar a Perfilados.
- `[Supuesto]` Las decisiones pendientes de Alan usan su default del Manual §7 y del plan.
- Grupo Salesforce (creado después del plan): **se incluye**, marcado «fuera del plan», porque Alan pidió «cámbialo en el artefacto, con los campos totales» (11-dic, 18:30). Sigue pendiente que confirme si es parte del nuevo funnel.
- Campaña (1882691) y Lead ID (1892485) se incluyen: el plan retira sus duplicados y conserva estos como originales.

**Criterios de aceptación**
1. Cada campo coincide con el inventario v2: nivel, pestaña, orden, tipo, edición, estado, obligatorio y opciones.
2. Ningún campo ni opción sin fuente; ningún campo retirado ni fuera del funnel.
3. Los obligatorios por etapa son los del plan y Guardar los valida.
4. El archivo ofrece los 25 motivos vigentes, menos los 7 reservados al robot o al motor.
5. Se cumplen todos los criterios de v1: controles, foco, fechas dd/mm/aaaa, móvil, las 4 combinaciones, contraste y XSS.

## 2–5
- **Ejecutor:** Claude.
- **Árbitro adversarial independiente:** dominio BDC, Kommo, UX con AI DS, QA de datos y privacidad.
- **Rúbrica:**

  | Criterio | Peso |
  |---|---|
  | Objetivo y requisitos | 25 |
  | Funcionalidad | 25 |
  | Fidelidad al modelo y al plan | 20 |
  | Pruebas | 15 |
  | Usabilidad | 10 |
  | Documentación | 5 |

- **Críticos:** los de v1, más dos nuevos:
  - un campo u opción sin fuente, o un campo retirado mostrado como vigente;
  - contradecir el plan o una R# sin señalarlo.
- **Umbral y límite:** ≥ 90, con 5 iteraciones como máximo.

## Iteraciones
| # | Puntuación | Críticos | Nota |
|---|---|---|---|
| 1 | 75 | 0 | V-01…V-15 (Salesforce, opciones con paréntesis, fechas del contacto, candado en B, R138, pruebas no independientes) |
| 2 | 85 | 0 | V-06 (vía calendario), V-16 casilla del contacto, V-17 marcas sin teclado, V-18, V-19 |
| 3 | 90 | 0 | Aprobado; V-20 (burbuja tapaba filas), V-21, V-22 corregidos en mini-ciclo |
| 3b | 94 | 0 | Mini-ciclo aprobado; V-23 (franja de detalle cortada en móvil) corregido después con 3 líneas y desplazamiento interno, verificado con pruebas (70/70) |
| E1 | 75 | 1 | Cambio de etapas: E-01 Reportado desde cualquier etapa (crítico), E-02 contado en Solicitud, E-03 «Sin definir», E-04 H4 incompleto, E-05…E-08 |

## Cambio de alcance 2 (Alan, 12-dic-2026, 08:49)
«Las etapas a elegir también deben ser las del nuevo funnel.» El selector de etapa pasa de las etapas de Kommo a las del Diseño vigente 1.0: 1 Totales · 2 Contactados · 3 Perfilados · 4 Asignados · 5 Asistidos · 6 Solicitud · 7 Autorizados · 8 Cierre, con las salidas Reportado y Base cerrada. Con esto, la decisión 23 queda resuelta en el panel: Perfilados sí es etapa.

**Criterio de aceptación 3 (sustituye al anterior):**
- Los obligatorios del plan, definidos por etapa de Kommo, se trasladan a su etapa del modelo: Gestionable y Contactada pasan a Contactados; Asignada a Asignados; ACE a Asignados con cita; H2H a Asistidos; los demás conservan su nombre.
- Al moverse se exigen los obligatorios de la etapa y los de las etapas que se brincan (R131). Para Asignados se exige además el perfil completo (R120).
- Reglas: no se regresa de etapa (R50); una base cerrada se reabre en Contactados (R87); el contado no pasa por Solicitud (R6).
- `[Supuesto]` Perfilados pide modelo y forma de compra; «Sin definir» no cuenta (default H12).
- `[Supuesto]` H4, default A: con cita se asigna aunque el perfil esté incompleto, con la marca «perfil incompleto»; sin cita se exige perfil completo (R120). En contado no se piden enganche ni plazo.
- Reglas: Reportado solo desde Cierre (R2, R5); el contado no entra a Solicitud y en Autorizados exige «Contado - pago o apartado validado» (R6, R102); Descarte solo en Totales y Contactados (§2.2, R15); al reabrir se limpia el Motivo de cierre (R129).
| E2 | 86 | 0 | E-11 contado en Solicitud por otro camino, E-13 Descarte tras reabrir; resto de E-05, E-10, E-12 |
| E3 | 94 | 0 | Aprobado. E-14 atendido después: ejemplo 2 sin proceso comercial para el camino del Descarte (91/91 pruebas) |
