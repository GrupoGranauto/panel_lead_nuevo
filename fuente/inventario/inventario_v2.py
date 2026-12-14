# Inventario v2 · campos del NUEVO funnel para el panel del lead.
# Fuentes (base de conocimiento, paquete de Ventas Digitales del 11-dic-2026):
#  - kommo_implementacion/plan_implementacion.json r5.1 (28-nov-2026): catálogo de 220 campos con estado
#  - entrega_customer_journey/cj_data.json: etapas del modelo (E1–E10) por campo y «para qué»
#  - customer_journey/motivos/catalogo_motivos.json v8: 25 motivos vigentes
#  - kommo_hoy.json: opciones reales de los campos que ya existen (GET 11-dic-2026, solo lectura)
import json, re, os
AQUI = os.path.dirname(os.path.abspath(__file__)); F = lambda n: os.path.join(AQUI, 'fuentes', n)
P = json.load(open(F('plan_implementacion.json')))
CJ = {c['id']: c for c in json.load(open(F('cj_data.json')))['campos']}
MOT = json.load(open(F('catalogo_motivos.json')))
KH = json.load(open(F('kommo_hoy.json')))
KF = {f['id']: f for t in KH['tabs'] for f in t['fields'] if isinstance(f['id'], int)}
KTAB = {f['id']: t['name'] for t in KH['tabs'] for f in t['fields'] if isinstance(f['id'], int)}

def ref(c): return c['ref'].split(' | ')[0]
CAT = {ref(c): c for c in P['campos']}
EST = {'existe': 'Existe', 'modificar': 'Modificar', 'crear': 'Nuevo', 'renombrar': 'Renombrar', 'retirar': 'Retirar'}
TIPO = {'select': 'select', 'multiselect': 'multiselect', 'checkbox': 'checkbox', 'date': 'date', 'date_time': 'date_time', 'numeric': 'numeric', 'text': 'text', 'textarea': 'textarea', 'url': 'url', 'radiobutton': 'select'}
ETQ = {'E1': 'Totales', 'E2': 'Contactados', 'E3': 'Gestionables', 'E4': 'Perfilados', 'E5': 'Asignados', 'E6': 'Asistidos', 'E7': 'Solicitud', 'E8': 'Autorizados', 'E9': 'Cierre', 'E10': 'Reportado'}

# ---- etapas del NUEVO funnel (Diseño vigente 1.0 §2.1). Alan, 12-dic-2026: «las etapas a elegir también deben ser las del nuevo funnel».
# Los obligatorios del plan (por etapa de Kommo) se trasladan a la etapa del modelo equivalente.
STAGES = [
  ('m1', 'Totales', 'existe', 'Entra a la bandeja de Kommo (R112, R122)', 'Incoming leads / Oportunidades totales'),
  ('m2', 'Contactados', 'existe', 'El cliente responde, aunque sea al robot (R14)', 'Oportunidad gestionable + Oportunidad contactada'),
  ('m3', 'Perfilados', 'crear', 'Perfil incompleto o completo (R19, R120)', 'Sin etapa en el plan (decisión 23); aquí sí es etapa'),
  ('m4', 'Asignados', 'existe', 'El EBDC asigna a un APV, con o sin cita (R21, R97)', 'Oportunidad asignada + Oportunidad ACE (con cita)'),
  ('m5', 'Asistidos', 'existe', 'El cliente vino, o videollamada / domicilio (R64, R127)', 'Oportunidad H2H'),
  ('m6', 'Solicitud', 'existe', 'Solicitud de crédito; el contado no pasa por aquí (R6, R125)', 'Solicitud'),
  ('m7', 'Autorizados', 'crear', 'Crédito aprobado; en contado, pago o apartado validado (R1, R102)', 'Autorizado (nueva en el plan)'),
  ('m8', 'Cierre', 'existe', 'Unidad facturada (R2, R5)', 'Cierre'),
  ('142', 'Reportado', 'existe', 'Salida: reportado en RCN = ganado (R5, R128)', 'Reportado (142)'),
  ('143', 'Base cerrada', 'existe', 'Salida: En espera, Descarte o Perdida con motivo (R75, R136)', 'Archivados (143)')]
STAGE_KEY = {'OD › Gestionable': 'm2', 'OD › Contactada': 'm2', 'OD › Asignada': 'm4',
  'OD › ACE': 'm4c', 'OD › ACE (se mueve desde H2H)': 'm4c', 'OD › H2H': 'm5', 'OD › H2H (nuevo)': 'm5',
  'OD › Solicitud': 'm6', 'OD › Solicitud (Sol 1)': 'm6', 'OD › Autorizado (nuevo)': 'm7',
  'OD › Cierre': 'm8', 'OD › 142': '142', '143 de los 12 embudos de venta': '143'}
EXTRA_REQ = {'m3': [1866774, 1854514]}   # [Supuesto] default H12 del Manual (decisión 44): modelo y forma de compra para Perfilados
PERFIL_R120 = {'auto': 1866774, 'forma': 1854514, 'enganche': 1857626, 'mensualidad': 1889795, 'plazo': 1890483, 'intencion': 1890493}

# ---- motivos vigentes (catálogo v8)
BASE = {'MD': 'Descarte', 'MP': 'Perdida', 'ME': 'En espera'}
MOTIVOS = [{'id': m['id'], 'nombre': m['nombre'], 'base': BASE[m['id'][:2]], 'accion': m['kommo']['accion'], 'quien': m.get('quien')} for m in MOT['motivos']]
MOT_NOMBRES = [m['nombre'] for m in MOTIVOS]
MOT_RESERVADOS = ['D - Nunca contestó.', 'D - Contestó sin pedir un auto.', 'D - Sin medio de contacto.', 'D - Duplicado unido.', 'P - Crédito aprobado vencido.', 'P - No asistió y no reagendó.', 'E - En rescate tras faltar a la cita.']

def kopts(kid): return list(KF[kid]['options']) if kid in KF else []

# ---- opciones resueltas (lo que el plan resume, se toma de Kommo hoy; lo nuevo, del plan)
def options(c):
    r, kid, o = ref(c), c['kommo_id'], c['opciones']
    if r == 'CA-004': return kopts(1866500) + ['Llamada', 'Instagram', 'Alta manual', 'Campaña', 'Walk-in digital', 'Flotilla derivada']
    if r == 'CA-022': return kopts(1889109) + ['Asistencia declarada']
    if r == 'CA-023': return kopts(1876419) + ['Domicilio']
    if r == 'CA-031': return kopts(1897574) + ['EBDC']
    if r == 'CA-032': return MOT_NOMBRES
    if r == 'CA-102': return kopts(1889297) + ['Contado - pago o apartado validado']
    if r == 'CA-170': return kopts(1866774)
    if kid in KF and KF[kid]['options']: return kopts(kid)
    if r == 'CA-033': return ['Suscrito', 'Desuscrito']
    if c['tipo_kommo'] in ('select', 'multiselect'):
        # se quitan solo las descripciones (no son opciones) y las marcas de referencia del plan «(N5)»
        return [re.sub(r'\s*\(N\d+\)$', '', x) for x in o if not re.match(r'^(id de|\(una opción)', x)]
    return []

# ---- grupos: A = lo captura/consulta el asesor (edición abierta); B = sistema (solo API: motor, robots, IA)
GROUPS = [
 ('A', 'contacto', 'Contacto y origen', 'Datos de entrada, canal y primer contacto (E1–E2).',
  ['NAT-responsible', 'CA-003', 'CA-002', 'KH-1882691', 'KH-1892485', 'CA-004', 'CA-007', 'CA-008', 'CA-035', 'CA-179', 'CA-180', '1890393', 'CA-167', 'CA-005', 'CA-006', 'CA-055', 'CA-056', 'CA-059', 'CA-185', 'CA-178']),
 ('A', 'perfil', 'Perfil y cotización', 'Perfil comercial (R19, R120) y momento crítico Cotizado (E3–E4).',
  ['CA-011', 'CA-012', 'NAT-price', 'CA-013', 'CA-014', 'CA-015', 'CA-016', 'CA-017', 'CA-018', 'CA-019', 'CA-020', 'CA-063', 'CA-064', 'CA-065']),
 ('A', 'asignacion', 'Asignación y cita', 'APV, cita y confirmación (E5).',
  ['CA-010', 'CA-026', 'CA-025', 'CA-009', 'CA-021', 'CA-024', 'CA-023', 'CA-022', 'CA-098', 'CA-076', 'CA-079', 'CA-083']),
 ('A', 'asistencia', 'Asistencia', 'Visita y momentos críticos de piso (E6).',
  ['CA-121', 'CA-122', 'CA-099', 'CA-100', 'CA-110', 'CA-125', 'CA-111', 'CA-126', 'CA-127']),
 ('A', 'solicitud', 'Solicitud y autorización', 'Un registro por solicitud (R125) y autorización (E7–E8).',
  ['CA-101', 'SOL', 'CA-102', 'CA-138', 'CA-139', 'CA-140', 'CA-141']),
 ('A', 'cierre', 'Cierre y venta', 'Facturación, reporte en RCN y Seekop (E9–E10).',
  ['CA-103', 'CA-104', 'CA-105', 'CA-106', 'CA-150', 'CA-151', 'CA-146', 'CA-148']),
 ('A', 'base', 'Base cerrada y candado', 'Motivo, En espera, pausas y candado (R75, R136, R138).',
  ['CA-032', 'CA-042', 'CA-090', 'CA-091', 'CA-182', 'CA-189', 'CA-034', 'CA-198', 'CA-161', 'CA-152']),
 ('B', 'embudo', 'Embudo y estado', 'Etapa máxima, gestionable y fechas por etapa.',
  ['CA-043', 'CA-044', 'CA-045', 'CA-028', 'CA-029', 'CA-030', 'CA-031', 'CA-184', 'CA-074', 'CA-092', 'CA-041', 'CA-108', 'CA-036', 'CA-113', 'CA-046', 'CA-183', 'CA-170', 'CA-171',
   '1895406', 'CA-112', 'CA-174', 'CA-175', 'CA-176', 'CA-186', 'CA-177', 'CA-107', '1895420']),
 ('B', 'relojes', 'Primer contacto y llamadas', 'Reloj C1b, intentos del robot y llamadas (CloudTalk).',
  ['CA-047', 'CA-048', 'CA-049', 'CA-050', 'CA-051', 'CA-052', 'CA-053', 'CA-054', 'CA-057', 'CA-058', 'CA-095', 'CA-096', 'CA-060', 'CA-061', 'CA-062', 'CA-196', 'CLOUDTALK']),
 ('B', 'apv', 'APV y cita (sistema)', 'Asignación real, nota del APV y confirmaciones.',
  ['CA-075', 'CA-080', 'CA-077', 'CA-078', 'CA-128', 'CA-129', 'CA-163', 'CA-164', 'CA-165', 'CA-166', 'CA-027', 'CA-081', 'CA-082', 'CA-097', 'CA-114', 'CA-115', 'CA-116', 'CA-117', 'CA-118', 'CA-119', 'CA-120']),
 ('B', 'plazos', 'Asistencia, solicitud y plazos', 'SNV, solicitudes, plazos y contado.',
  ['CA-123', 'CA-124', 'CA-066', 'CA-134', 'CA-135', 'CA-136', 'CA-137', 'CA-162', 'CA-142', 'CA-143']),
 ('B', 'credito', 'Crédito, venta y Seekop', 'Crédito del EBDC (C11), Seekop (C14) y Meta.',
  ['CA-084', 'CA-144', 'CA-085', 'CA-086', 'CA-087', 'CA-088', 'CA-109', 'CA-145', 'CA-147', 'CA-149', 'CA-172', 'CA-187']),
 ('B', 'duplicados', 'Duplicados y reingresos', 'Unión por teléfono, reaperturas y lead hijo (C12).',
  ['CA-067', 'CA-068', 'CA-069', 'CA-070', 'CA-071', 'CA-072', 'CA-073', 'CA-168', 'CA-169']),
 ('B', 'campanas', 'Base cerrada y campañas', 'Toques del robot, campañas, derivación y pausas.',
  ['CA-153', 'CA-154', 'CA-155', 'CA-156', 'CA-157', 'CA-158', 'CA-159', 'CA-160', 'CA-089', 'CA-173', 'CA-197']),
 ('B', 'robots', 'Mensajería y control de robots', 'Números de WhatsApp, ventana de 24 h y cola de bots (C4, C6).',
  ['CA-093', 'CA-094', 'CA-190', 'CA-191', 'CA-192', 'CA-193', 'CA-194', 'CA-195']),
]
CONTACT = ['CA-001', 'CA-033', 'CA-037', 'CA-038', 'CA-039', 'CA-040', 'CA-181']

def mk(c, name=None, tipo=None, opts=None, sub=None, required=None):
    r = ref(c)
    req = [STAGE_KEY[x] for x in c['obligatorio_en']] if required is None else required
    et = CJ.get(r, {}).get('etapas', [])
    api = c['edicion'] == 'API'
    t = TIPO[tipo or c['tipo_kommo']]
    o = options(c) if opts is None else opts
    if t in ('select', 'multiselect') and not o: t = 'text'   # lista sin opciones definidas en la fuente: se muestra como texto
    return {'id': (c['kommo_id'] or r) if not sub else f"{r}{sub}", 'ref': r, 'kommo_id': c['kommo_id'], 'name': name or c['nombre'],
            'type': t, 'api': api, 'options': o, 'estado': EST[c['estado']], 'quien': c['quien_escribe'],
            'required': req, 'etapas': [ETQ[e] for e in et], 'cambio': c.get('cambio', ''), 'para_que': CJ.get(r, {}).get('para_que', '')}

KEEP = {1882691: 'Duplica-retirado 1892487 «Campaña (segundo)»: el plan conserva 1882691 como el campo original.',
        1892485: 'Duplica-retirado 1892914 «Lead ID (grupo Data)»: el plan conserva 1892485 como el campo original.'}
def expand(r):
    if r.startswith('NAT-'):
        k = r[4:]
        return [{'id': k, 'ref': 'nativo', 'kommo_id': None, 'name': 'Usuario resp.' if k == 'responsible' else 'Venta', 'type': 'user' if k == 'responsible' else 'price',
                 'api': False, 'options': KH['tabs'][0]['fields'][0]['options'] if k == 'responsible' else [], 'estado': 'Nativo',
                 'quien': 'EBDC (dueño del registro, R26)' if k == 'responsible' else 'EBDC, Auto Insights IA (enganche, Manual §1.8)', 'required': [], 'etapas': [],
                 'cambio': 'Campo nativo de Kommo', 'para_que': ''}]
    if r.startswith('KH-'):
        kid = int(r[3:]); f = KF[kid]
        return [{'id': kid, 'ref': f'Kommo {kid}', 'kommo_id': kid, 'name': f['name'], 'type': f['type'], 'api': f['api'], 'options': f['options'], 'estado': 'Existe',
                 'quien': 'No definido en el plan', 'required': [], 'etapas': [], 'cambio': KEEP[kid] + ' Edición: la de Kommo hoy (' + ('solo API' if f['api'] else 'editable') + ').', 'para_que': 'Se conserva (plan r5.1, retiro de su duplicado)'}]
    c = CAT[r]
    if r == 'CA-040': return [mk(c, 'Consentimiento recontacto - texto', 'textarea', [], '.1'), mk(c, 'Consentimiento recontacto - fecha', 'date', [], '.2'), mk(c, 'Consentimiento: candado solo de este lead', 'checkbox', [], '.3')]
    if r == 'CA-181': return [mk(c, 'Re-suscripción - evidencia', 'textarea', [], '.1'), mk(c, 'Re-suscripción - fecha', 'date', [], '.2')]
    if r == 'CA-129': return [mk(c, 'Primer contacto APV - fecha', 'date_time', [], '.1'), mk(c, 'Primer contacto APV - fuente', 'select', ['Cliente', 'Formulario APV', 'Visita'], '.2')]
    if r == 'CA-152': return [mk(c, 'Anular movimiento', 'checkbox', [], '.1'), mk(c, 'Anular movimiento - motivo', 'text', [], '.2')]
    if r == 'CA-157': return [mk(c, 'Última campaña', 'text', [], '.1'), mk(c, 'Última campaña - fecha', 'date_time', [], '.2')]
    if r == 'CA-166': return [mk(c, 'Solicitud APV - lead OD', 'numeric', [], '.1'), mk(c, 'Solicitud APV - APV', 'text', [], '.2')]
    if r == 'CA-096': return [mk(c, 'Intento C1b - fechas programadas', 'textarea', [])]
    if r == 'CA-069': return [mk(c, 'Fuentes de reingreso', 'textarea', [])]
    if r == 'CA-141': return [mk(c, 'Comprobante de pago o apartado adjunto', 'checkbox', [])]
    if r == 'CA-019': return [mk(c, 'Seminuevo como enganche', 'checkbox', [])]
    if r in ('CA-084', 'CA-144', 'CA-086', 'CA-051'): return [mk(c, None, 'text', [])]   # id de usuario: se muestra el nombre
    if r in ('CA-068', 'CA-169', 'CA-150'): return [mk(c, None, 'numeric', [])]
    if r == 'CA-109': return [mk(c, 'Datos Seekop OK (hoy «Perfil completo Seekop»)')]
    return [mk(c)]

def solicitudes():
    out = []
    for n in (1, 2, 3):
        for r, nm in (('CA-130', 'Financiera'), ('CA-131', 'Fecha ingreso'), ('CA-132', 'Resultado'), ('CA-133', 'Fecha resultado')):
            c = CAT[r]; req = [STAGE_KEY[x] for x in c['obligatorio_en']] if n == 1 else []
            f = mk(c, f'Sol {n} · {nm}', None, None, f'.{n}', req); f['bloque'] = f'Solicitud {n}'; out.append(f)
    return out

def cloudtalk():
    t = next(t for t in KH['tabs'] if t['key'] == 'llamadas'); base = CAT['1897526']
    return [{'id': f['id'], 'ref': 'CloudTalk', 'kommo_id': f['id'], 'name': f['name'], 'type': f['type'], 'api': True, 'options': [], 'estado': 'Existe',
             'quien': base['quien_escribe'], 'required': [], 'etapas': [], 'cambio': base['cambio'], 'para_que': 'Telefonía integrada (R78)'} for f in t['fields']]

tabs, used = [], set()
for nivel, key, name, desc, refs in GROUPS:
    fields = []
    for r in refs:
        if r == 'SOL': fields += solicitudes(); used.update(['CA-130', 'CA-131', 'CA-132', 'CA-133']); continue
        if r == 'CLOUDTALK': fields += cloudtalk(); used.add('1897526'); continue
        fields += expand(r); used.add(r)
    tabs.append({'nivel': nivel, 'key': key, 'name': name, 'desc': desc, 'fields': fields})
sf = next(x for x in KH['tabs'] if x['key'] == 'salesforce')
tabs.insert(7, {'nivel': 'A', 'key': 'salesforce', 'name': 'Salesforce LMS', 'desc': 'Integración con Salesforce LMS de Nissan.',
  'note': 'Existe en Kommo, pero se creó después del plan de implementación (28-nov). Se incluye porque Alan pidió los campos totales (11-dic); falta que confirme si forma parte del nuevo funnel.',
  'fields': [{'id': f['id'], 'ref': 'Kommo', 'kommo_id': f['id'], 'name': f['name'], 'type': f['type'], 'api': f['api'], 'options': f['options'], 'estado': 'Existe · fuera del plan',
              'quien': 'EBDC / integración Salesforce', 'required': [], 'etapas': [], 'cambio': 'No está en el plan r5.1', 'para_que': 'Salesforce LMS'} for f in sf['fields']]})
for t_ in tabs:
    if t_['nivel'] == 'B': t_['note'] = 'Solo lectura: estos campos los escribe el motor, un robot o Auto Insights IA. El asesor los consulta.'
contact = [f for r in CONTACT for f in expand(r)]; used.update(CONTACT)
SAN = lambda i: i.replace('.', '_') if isinstance(i, str) else i
for f in [f for t_ in tabs for f in t_['fields']] + contact: f['id'] = SAN(f['id'])
for f in [f for t_ in tabs for f in t_['fields']]:
    if f['id'] == 1893368: f['options_asesor'] = [m for m in f['options'] if m not in MOT_RESERVADOS]
    if f['id'] in (1866774, 'CA-170'): f['cambio'] = (f['cambio'] + ' ' if f['cambio'] else '') + 'Ojo: el plan dice «32 modelos Nissan», pero la lista de Kommo incluye Mitsubishi y «Otras marcas».'

retirados = [c for c in P['campos'] if c['estado'] == 'retirar']
faltan = [ref(c) for c in P['campos'] if c['estado'] != 'retirar' and ref(c) not in used]
plan_ids = {c['kommo_id'] for c in P['campos'] if c['kommo_id']} | {f['id'] for f in cloudtalk()}
incl = {f['id'] for t_ in tabs for f in t_['fields']}
fuera = [(KTAB[k], f['name'], k) for k, f in KF.items() if k not in plan_ids and k not in incl]

USERS = KH['tabs'][0]['fields'][0]['options']

stages = []
for sid, nm, acc, cuando, kommo in STAGES:
    req = [f['id'] for t in tabs for f in t['fields'] if sid in f['required']] + EXTRA_REQ.get(sid, [])
    st = {'id': sid, 'name': nm, 'estado': 'Nuevo' if acc == 'crear' else 'Existe', 'cuando': cuando, 'kommo': kommo, 'required': req, 'won': sid == '142', 'lost': sid == '143'}
    if sid == 'm4':
        st['required_if'] = {'field': 1895422, 'value': 'Asignado con cita', 'fields': [f['id'] for t in tabs for f in t['fields'] if 'm4c' in f['required']]}
        st['perfil_completo'] = PERFIL_R120
    stages.append(st)

DATA = {'source': 'Plan de implementación en Kommo r5.1 (28-nov-2026), Customer Journey aprobado, catálogo de motivos v8 y opciones de Kommo leídas el 11-dic-2026',
        'pipeline': {'name': 'Oportunidad digital', 'stages': stages},
        'etapa_maxima': CAT['CA-043']['opciones'], 'tabs': tabs, 'contact_fields': contact, 'users': USERS,
        'motivos': MOTIVOS, 'motivos_asesor': [m for m in MOTIVOS if m['nombre'] not in MOT_RESERVADOS], 'motivos_reservados': MOT_RESERVADOS, 'tags': ['Gestionada', 'Atendido por humano', 'NO_CONTACTAR', 'IA Citado', 'DERIVADO', 'Cotizado', 'Citado']}

if __name__ == '__main__':
    assert not faltan, faltan
    assert all(s['required'] == [x for x in s['required']] for s in stages)
    nA = sum(len(t['fields']) for t in tabs if t['nivel'] == 'A'); nB = sum(len(t['fields']) for t in tabs if t['nivel'] == 'B')
    ids = [f['id'] for t in tabs for f in t['fields']] + [f['id'] for f in contact]
    assert len(ids) == len(set(ids)), 'ids duplicados'
    print('A', nA, 'B', nB, 'contacto', len(contact), 'retirados', len(retirados), 'fuera del funnel', len(fuera))
    json.dump(DATA, open(os.path.join(AQUI, '..', 'datos', 'data_panel.json'), 'w'), ensure_ascii=False)
    json.dump({'retirados': [(ref(c), c['nombre'], c['cambio']) for c in retirados], 'fuera': fuera}, open(os.path.join(AQUI, 'anexos_v2.json'), 'w'), ensure_ascii=False)
