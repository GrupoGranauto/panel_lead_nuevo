import json, os, collections as C
AQUI = os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(AQUI, '..', 'datos', 'data_panel.json'))); a=json.load(open(os.path.join(AQUI, 'anexos_v2.json')))
T={'select':'lista','multiselect':'multiselección','checkbox':'casilla','text':'texto','textarea':'texto largo','numeric':'número','date':'fecha','date_time':'fecha y hora','url':'liga'}
SN={s['id']:s['name'] for s in d['pipeline']['stages']}; SN['m4c']='Asignados (con cita)'
def opts(o): return '' if not o else (' · '.join(o) if len(o)<=40 else f"{len(o)} opciones (las de Kommo hoy)")
allf=[f for t in d['tabs'] for f in t['fields']]
cnt=C.Counter(f['estado'] for f in allf+d['contact_fields'])
L=["# Inventario v2 · Panel del lead del NUEVO funnel","",
f"**Fuente:** {d['source']}. Fuentes en `fuente/inventario/fuentes/`: `kommo_implementacion/plan_implementacion.json` (220 campos con estado), `entrega_customer_journey/cj_data.json` (etapas E1–E10 por campo) y `customer_journey/motivos/catalogo_motivos.json` (v8).","",
"**Regla:** el panel lleva los campos del nuevo funnel. Si el campo ya existe en Kommo, se usan sus opciones reales; si es nuevo, las del plan. Los campos que el plan retira o que el nuevo funnel no usa **no** se muestran (anexos).","",
"## Resumen","",
f"| Nivel | Qué es | Campos |","|---|---|---|",
f"| **A · Asesor** | Lo que el EBDC captura y consulta (edición abierta) | {sum(len(t['fields']) for t in d['tabs'] if t['nivel']=='A')} |",
f"| **B · Sistema** | Lo que escriben el motor, los robots o la IA (solo lectura en la tarjeta) | {sum(len(t['fields']) for t in d['tabs'] if t['nivel']=='B')} |",
f"| Contacto | Tarjeta del contacto | {len(d['contact_fields'])} |",
f"| Nativos de Kommo | Usuario resp., Venta | 2 |","",
"Estado de los campos (A + B + contacto): "+" · ".join(f"**{k}** {v}" for k,v in cnt.most_common())+". Los bloques compuestos del plan (Sol 1/2/3, «texto + fecha», «casilla + motivo») se separan en sus campos.","",
"## Etapas del nuevo funnel (las que elige el asesor)","",
"Alan, 12-dic-2026: «las etapas a elegir también deben ser las del nuevo funnel». Son las del Diseño vigente 1.0 (§2.1); Gestionable es un estado, no una etapa. Los obligatorios del plan (definidos por etapa de Kommo) se trasladan a la etapa del modelo equivalente; al moverse se exigen los de la etapa y los de las que se brincan (R131). Con esto queda resuelta en el panel la decisión 23 del Manual: Perfilados sí es etapa.","",
"| # | Etapa | Se cumple cuando | Equivale en Kommo (plan r5.1) | Obligatorios propios |","|---|---|---|---|---|"]
FN={f['id']:f['name'] for f in allf}
for i,s in enumerate(d['pipeline']['stages'],1):
    extra=''
    if s.get('required_if'): extra=' · con cita, además: '+', '.join(FN[x] for x in s['required_if']['fields'])+' · perfil completo (R120)'
    L.append(f"| {i} | {s['name']} | {s['cuando']} | {s['kommo']} | {', '.join(FN[x] for x in s['required']) or '—'}{extra} |")
L+=["","**Reglas al elegir etapa:** no se regresa (solo el coordinador, R50); Reportado solo desde Cierre y es final (R2, R5); una base cerrada se reabre en Contactados como «Reactivado», con el motivo limpio y su etapa máxima (R87, R129); el contado no entra a Solicitud y en Autorizados exige «Contado - pago o apartado validado» (R6, R102); Descarte solo en Totales y Contactados (§2.2, R15). `[Supuesto]` Perfilados pide modelo y forma de compra, y «Sin definir» no cuenta (default H12, decisión 44). Para Asignados sin cita se exige perfil completo (R120); con cita se asigna con la marca «perfil incompleto» (default A de H4, decisión 41); en contado no se piden enganche ni plazo."]
L+=["",f"**Motivos de cierre vigentes (catálogo v8, {len(d['motivos'])}):**","","| Base | Motivo | En Kommo |","|---|---|---|"]
for m in d['motivos']: L.append(f"| {m['base']} | {m['nombre']} | {m['accion']} |")
L+=["",f"Reservados al robot o al motor (el asesor no los elige): {' · '.join(d['motivos_reservados'])}. Los 20 motivos viejos quedan como «(histórico)» y no se ofrecen.",""]
for nivel,tit in (('A','Nivel A · Asesor (edición abierta)'),('B','Nivel B · Sistema (solo lectura: motor, robots, IA)')):
    L+=[f"## {tit}",""]
    for t in [t for t in d['tabs'] if t['nivel']==nivel]:
        L+=[f"### {t['name']} · {len(t['fields'])} campos","",t['desc'],"","| Campo | Kommo | Estado | Tipo | Quién escribe | Obligatorio en | Etapas del modelo | Opciones |","|---|---|---|---|---|---|---|---|"]
        for f in t['fields']:
            L.append(f"| {f['name']} | {f['kommo_id'] or f['ref']} | {f['estado']} | {T.get(f['type'],f['type'])} | {f['quien']} | {', '.join(SN[x] for x in f['required']) or '—'} | {', '.join(f['etapas']) or '—'} | {opts(f['options'])} |")
        L.append("")
L+=["## Tarjeta de contacto","","| Campo | Kommo | Estado | Edición | Opciones |","|---|---|---|---|---|","| Nombre | nativo | Existe | Asesor | — |"]
for f in d['contact_fields']: L.append(f"| {f['name']} | {f['kommo_id'] or f['ref']} | {f['estado']} | {'Sistema' if f['api'] else 'Asesor'} | {opts(f['options'])} |")
L+=["","## Notas de opciones","","- **Auto (1866774) y Modelo original (CA-170):** el plan dice «32 modelos Nissan», pero la lista real de Kommo (que es la que se usa) trae 32 opciones que incluyen modelos Mitsubishi (Mirage, Xpander, Montero, L200, Outlander) y «Otras marcas». Diferencia a confirmar con Alan.","- **Campaña (1882691) y Lead ID (1892485):** el plan no dice quién los escribe; se conservan porque el plan retira sus duplicados (1892487 y 1892914). Edición: la de Kommo hoy.","- **Salesforce LMS (13 campos):** no está en el plan (se creó después); se incluye porque Alan pidió los campos totales."]
L+=["","## Anexo 1 · Campos que el plan retira (no se muestran)","","| Ref | Campo | Por qué |","|---|---|---|"]+[f"| {r} | {n} | {c.split('. Retiro')[0]} |" for r,n,c in a['retirados']]
L+=["","## Anexo 2 · Campos de Kommo hoy que el nuevo funnel no usa (no se muestran)","","El plan solo cataloga los campos que alguna pieza del flujo usa. Estos existen en Kommo pero ninguna pieza del nuevo funnel los lee ni los escribe:",""]
g=C.defaultdict(list)
for tab,n,k in a['fuera']: g[tab].append(n)
for tab,ns in g.items(): L.append(f"- **{tab}** ({len(ns)}): {' · '.join(ns)}")
L+=["","> El grupo **Salesforce** (13 campos) se creó en Kommo después del plan (28-nov). Se incluye en el panel (nivel A, pestaña «Salesforce LMS», marcado «fuera del plan») porque Alan pidió los campos totales el 11-dic; queda pendiente su confirmación."]
open(os.path.join(AQUI, '..', '..', 'docs', 'inventario_v2.md'),'w').write("\n".join(L)); print(len("\n".join(L)))
