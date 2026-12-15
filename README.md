# Panel del lead · nuevo funnel · Grupo Gran Auto

Panel interactivo del lead tal como lo verá el asesor BDC en el **nuevo funnel de Ventas Digitales** (Nissan, solo autos nuevos). Sirve para validar el diseño del funnel en Kommo **antes** de implementarlo.

En el panel se puede:
- consultar y capturar los campos del lead;
- mover las etapas;
- archivar con el motivo;
- ver qué campos existen hoy en Kommo y cuáles hay que crear o modificar.

Es una **réplica de diseño**: no se conecta a Kommo ni a ninguna base de datos, el cliente es ficticio y lo que se guarda vive solo en el navegador de quien lo usa. **Uso interno.**

- Versión publicada para revisión: https://claude.ai/artifact/VoBtu2pQoSBhEbj1gCDsS9 (privada).
- Responsable del contenido: Alan Arellano.
- Aprobado con metodología GAUNT: árbitro adversarial independiente, 94/100 y 91 pruebas automáticas.

## Para subirlo (Coolify)

Es **un solo archivo estático**: `index.html`. Ya trae dentro los logos, los datos y todo el código, así que no necesita backend, base de datos ni variables de entorno.

**Opción A · Coolify con el Dockerfile (recomendada):**
1. En Coolify, crea una aplicación desde este repo (rama `main`).
2. Build pack: **Dockerfile**. El puerto que expone es el **80** (nginx).
3. Asigna el dominio o subdominio que defina Alan y despliega.

**Opción B · cualquier hosting estático:** sube `index.html` tal cual (nginx, Apache, Netlify, etc.).

**Dependencias externas:** solo Google Fonts (Maven Pro, Montserrat y Saira). Si no cargan, la página funciona igual con fuentes del sistema.

**Antes de abrirlo a más gente:** confirma con Alan quién debe verlo. Las listas traen los **nombres reales de APV y ejecutivos BDC** (son las opciones reales de Kommo). La página trae `noindex, nofollow` para que no la indexen los buscadores.

## Qué contiene

| Parte | Qué es |
|---|---|
| **Etapas** | Las del nuevo funnel: 1 Totales · 2 Contactados · 3 Perfilados · 4 Asignados · 5 Asistidos · 6 Solicitud · 7 Autorizados · 8 Cierre, y las salidas Reportado y Base cerrada. Gestionable es un estado, no una etapa. |
| **A · Asesor** | 105 campos editables en 8 pestañas: Contacto y origen, Perfil y cotización, Asignación y cita, Asistencia, Solicitud y autorización, Cierre y venta, Base cerrada y candado, Salesforce LMS. |
| **B · Sistema** | 137 campos de solo lectura en 8 pestañas. Equivalen a los campos «solo API» de Kommo: los escriben el Motor BDC, los robots o Auto Insights IA. |
| **Contacto** | 10 campos de la tarjeta del contacto. |
| **Marca por campo** | Existe · Modificar · Nuevo · Renombrar · Nativo · Fuera del plan. La franja «detalle» al pie dice quién escribe el campo y qué cambia. |
| **Reglas** | Obligatorios del plan por etapa (acumulados al brincar, R131) y perfil completo para asignar sin cita (R120). No se regresa de etapa (R50); Reportado solo desde Cierre; la base cerrada se reabre en Contactados (R87); el contado no pasa por Solicitud (R6, R102); Descarte solo antes del proceso comercial. |
| **Ejemplos** | Lead de ejemplo en Contactados. En el menú «…», el ejemplo 2 (lead nuevo sin proceso comercial) muestra el camino del Descarte. |

La explicación completa de cada campo (estado, quién lo escribe, en qué etapa es obligatorio y sus opciones) está en `docs/inventario_v2.md`.

## Estructura

```
index.html                        página lista para publicar (se genera)
Dockerfile, .dockerignore         nginx para Coolify
fuente/
  template.html                   código de la página (marcadores {{DATA}} y {{LOGO_*}})
  build.py                        arma index.html
  datos/data_panel.json           datos del panel (campos, etapas, motivos)
  logos/                          logos oficiales de Auto Insights y Gran Auto
  inventario/inventario_v2.py     genera datos/data_panel.json desde las fuentes
  inventario/gen_md_v2.py         genera docs/inventario_v2.md
  inventario/fuentes/             plan de implementación en Kommo r5.1, Customer Journey, catálogo de motivos v8 y opciones de Kommo (11-dic-2026)
  pruebas/test.py                 91 pruebas automáticas (Playwright)
docs/                             brief GAUNT, inventario y entrega final