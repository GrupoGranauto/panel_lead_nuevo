# Pruebas del panel v2 (nuevo funnel). Chromium headless (Playwright), sin red: las fuentes de Google no cargan.
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
from playwright.async_api import async_playwright
URL = 'file://' + os.path.join(RAIZ, 'index.html')
D = json.load(open(os.path.join(RAIZ, 'fuente', 'datos', 'data_panel.json')))
import base64
LOGO = {k: 'data:image/png;base64,' + base64.b64encode(open(os.path.join(RAIZ, 'fuente', 'logos', k + '.png'), 'rb').read()).decode() for k in ('aids_light', 'aids_dark', 'gaa_light', 'gaa_dark')}
R = []; VER = '?'
def ok(n, c, e=''): R.append((n, bool(c), e))
F = {f['id']: f for t in D['tabs'] for f in t['fields']}
ST = {s['name']: s for s in D['pipeline']['stages']}
def lum(c):
    f = lambda v: (v/255)/12.92 if v/255 <= .03928 else ((v/255+.055)/1.055)**2.4
    return .2126*f(c[0]) + .7152*f(c[1]) + .0722*f(c[2])
def ratio(a, b): la, lb = lum(a), lum(b); return (max(la, lb)+.05)/(min(la, lb)+.05)
async def foc(pg): return await pg.evaluate('document.activeElement && (document.activeElement.id || document.activeElement.tagName)')
async def go(pg, key):
    t = next(x for x in D['tabs'] if x['key'] == key)
    await pg.evaluate("""([k,l])=>{ if(!document.querySelector(`[data-tab="${k}"]`)) document.querySelector(`[data-lvl="${l}"]`).click(); document.querySelector(`[data-tab="${k}"]`).click(); }""", [key, t['nivel']])
async def pick(pg, fid, text):
    await pg.click(f'[id="f-{fid}"]'); await pg.fill('#pop input', text); await pg.keyboard.press('Enter')

async def main():
    global VER
    async with async_playwright() as p:
        b = await p.chromium.launch(); VER = b.version
        ctx = await b.new_context(viewport={'width': 1280, 'height': 900}, locale='es-MX'); pg = await ctx.new_page(); errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(400)


        # 0. Verificación INDEPENDIENTE contra las fuentes (no contra data_panel.json)
        import re as _re
        PL = json.load(open(os.path.join(RAIZ, 'fuente', 'inventario', 'fuentes', 'plan_implementacion.json'))); KH = json.load(open(os.path.join(RAIZ, 'fuente', 'inventario', 'fuentes', 'kommo_hoy.json')))
        MOT = json.load(open(os.path.join(RAIZ, 'fuente', 'inventario', 'fuentes', 'catalogo_motivos.json')))
        KO = {f['id']: f['options'] for t in KH['tabs'] for f in t['fields'] if isinstance(f['id'], int)}
        dom = await pg.evaluate("""()=>{ const out={}; for (const t of document.querySelectorAll('#tabs .tab')) {} return out }""")
        # recolecta el DOM de todas las pestañas: id -> (nivel, api, estado)
        seen = {}
        for t in D['tabs']:
            await go(pg, t['key'])
            for r in await pg.eval_on_selector_all('#lb > .row', 'els=>els.map(r=>[r.dataset.row, r.classList.contains("api"), r.querySelector(".est").textContent])'):
                seen[r[0]] = (t['nivel'], r[1], r[2])
        prob = []
        EST = {'existe': 'Existe', 'modificar': 'Modificar', 'crear': 'Nuevo', 'renombrar': 'Renombrar'}
        for c in PL['campos']:
            ref = c['ref'].split(' | ')[0]
            if c['estado'] == 'retirar':
                if str(c['kommo_id'] or ref) in seen: prob.append((ref, 'retirado visible'))
                continue
            if c['entidad'] == 'contacto' or ref in ('1897526',): continue
            keys = [k for k in seen if k == str(c['kommo_id']) or k == ref or k.startswith(ref + '_')]
            if not keys: prob.append((ref, 'falta')); continue
            for k in keys:
                niv, api, est = seen[k]
                if (niv == 'B') != (c['edicion'] == 'API') or api != (c['edicion'] == 'API'): prob.append((ref, 'nivel/edición'))
                if est != EST[c['estado']]: prob.append((ref, 'estado', est))
        ok('Independiente: los 201 campos vigentes del plan están, con nivel A/B según su edición y su estado; ningún retirado visible', not prob, prob[:6])
        # opciones: existentes = Kommo (más las nuevas que el plan agrega); nuevas = plan sin descripciones ni «(N#)»
        prob = []
        ADD = {1866500: ['Llamada', 'Instagram', 'Alta manual', 'Campaña', 'Walk-in digital', 'Flotilla derivada'], 1889109: ['Asistencia declarada'], 1876419: ['Domicilio'], 1897574: ['EBDC'], 1889297: ['Contado - pago o apartado validado']}
        for c in PL['campos']:
            if c['estado'] == 'retirar' or c['edicion'] == 'API' or c['tipo_kommo'] not in ('select', 'multiselect') or c['entidad'] == 'contacto': continue
            ref = c['ref'].split(' | ')[0]
            if ref in ('CA-032', 'CA-129'): continue
            fid = c['kommo_id'] or (ref + '_1' if ref in ('CA-130', 'CA-132') else ref)
            if c['kommo_id'] in KO and KO[c['kommo_id']]: exp = KO[c['kommo_id']] + ADD.get(c['kommo_id'], [])
            else: exp = [_re.sub(r'\s*\(N\d+\)$', '', x) for x in c['opciones'] if not _re.match(r'^(id de|\(una opción)', x)]
            tk = next(t['key'] for t in D['tabs'] if any(str(f['id']) == str(fid) for f in t['fields']))
            await go(pg, tk); await pg.click(f'[id="f-{fid}"]')
            o = [x for x in await pg.eval_on_selector_all('#pop li[data-i]', 'e=>e.map(x=>x.textContent)') if x != 'Elegir (vacío)']
            await pg.keyboard.press('Escape')
            if o != exp: prob.append((ref, len(o), len(exp)))
        ok('Independiente: opciones de cada lista editable = Kommo (existente) o plan (nuevo), incluidas «Reagendó» y «Suplencia (titular)»', not prob, prob[:6])
        vig = [m['nombre'] for m in MOT['motivos']]
        res_m = {'D - Nunca contestó.', 'D - Contestó sin pedir un auto.', 'D - Sin medio de contacto.', 'D - Duplicado unido.', 'P - Crédito aprobado vencido.', 'P - No asistió y no reagendó.', 'E - En rescate tras faltar a la cita.'}
        await go(pg, 'base'); await pg.click('[id="f-1893368"]')
        mo = [x for x in await pg.eval_on_selector_all('#pop li[data-i]', 'e=>e.map(x=>x.textContent)') if x != 'Elegir (vacío)']; await pg.keyboard.press('Escape')
        ok('Independiente: Motivo de cierre = 25 vigentes v8 menos los 7 reservados', mo == [m for m in vig if m not in res_m], len(mo))
        for s in PL['campos']: pass
        req_plan = {}
        SK = {'OD › Gestionable': 'Contactados', 'OD › Contactada': 'Contactados', 'OD › Asignada': 'Asignados', 'OD › ACE': 'Asignados·cita', 'OD › ACE (se mueve desde H2H)': 'Asignados·cita', 'OD › H2H': 'Asistidos', 'OD › H2H (nuevo)': 'Asistidos', 'OD › Solicitud': 'Solicitud', 'OD › Solicitud (Sol 1)': 'Solicitud', 'OD › Autorizado (nuevo)': 'Autorizados', 'OD › Cierre': 'Cierre', 'OD › 142': 'Reportado', '143 de los 12 embudos de venta': 'Base cerrada'}
        for c in PL['campos']:
            for x in c['obligatorio_en']: req_plan.setdefault(SK[x], set()).add(c['ref'].split(' | ')[0])
        req_plan['Perfilados'] = {'CA-011', 'CA-014'}
        prob = []
        def refs(ids): return {(F[i]['ref'].split(' | ')[0] if F[i]['ref'] != 'nativo' else str(i)) for i in ids}
        for s in D['pipeline']['stages']:
            got = refs(s['required']); exp = req_plan.get(s['name'], set())
            if got != exp: prob.append((s['name'], sorted(got ^ exp)))
            if s.get('required_if') and refs(s['required_if']['fields']) != req_plan['Asignados·cita']: prob.append(('Asignados con cita', sorted(refs(s['required_if']['fields']) ^ req_plan['Asignados·cita'])))
        ok('Etapas = las 10 del nuevo funnel', [s['name'] for s in D['pipeline']['stages']] == ['Totales', 'Contactados', 'Perfilados', 'Asignados', 'Asistidos', 'Solicitud', 'Autorizados', 'Cierre', 'Reportado', 'Base cerrada'])
        ok('Independiente: obligatorios del plan trasladados a su etapa del modelo (más Perfilados H12)', not prob, prob)
        await go(pg, 'contacto')

        # 1. Inventario v2 = DOM: nombre, orden, nivel, edición, marca, tipo de control y opciones
        bad = []
        for t in D['tabs']:
            await go(pg, t['key'])
            rows = await pg.eval_on_selector_all('#lb > .row', 'els=>els.map(r=>({n:r.querySelector(".lab").childNodes[0].textContent, api:r.classList.contains("api"), est:r.querySelector(".est").textContent, pick:!!r.querySelector("[data-pick]"), date:!!r.querySelector("[data-date]"), ro:!!r.querySelector(".ro,.sw[disabled]")}))')
            if [r['n'] for r in rows] != [f['name'] for f in t['fields']]: bad.append((t['name'], 'orden'))
            for r, f in zip(rows, t['fields']):
                if r['api'] != f['api'] or (f['api'] and not r['ro']): bad.append((f['name'], 'edición'))
                if r['est'] != f['estado'].replace('Existe · fuera del plan', 'Fuera del plan'): bad.append((f['name'], 'marca'))
                if not f['api'] and f['type'] in ('select', 'multiselect', 'user') and not r['pick']: bad.append((f['name'], 'tipo'))
                if not f['api'] and f['type'] in ('date', 'date_time') and not r['date']: bad.append((f['name'], 'fecha'))
            for f in t['fields']:
                if f['api'] or f['type'] not in ('select', 'multiselect', 'user'): continue
                await pg.click(f'[id="f-{f["id"]}"]')
                o = [x for x in await pg.eval_on_selector_all('#pop li[data-i]', 'e=>e.map(x=>x.textContent)') if x != 'Elegir (vacío)']
                if o != (f.get('options_asesor') or f['options']): bad.append((f['name'], 'opciones', len(o)))
                await pg.keyboard.press('Escape')
        ok('Inventario v2 = DOM (242 campos en 16 pestañas: nombre, orden, nivel, edición, marca, tipo y opciones)', not bad, bad[:6])
        nA = sum(len(t['fields']) for t in D['tabs'] if t['nivel'] == 'A'); nB = sum(len(t['fields']) for t in D['tabs'] if t['nivel'] == 'B')
        ok('Conteos A/B en el selector de nivel (A 105, B 137)', f'({nA})' in await pg.text_content('[data-lvl=A]') and f'({nB})' in await pg.text_content('[data-lvl=B]'), (nA, nB))
        await go(pg, 'contacto')
        cl = await pg.eval_on_selector_all('.ct[data-ci="0"] .lab', 'e=>e.map(x=>x.childNodes[0].textContent)')
        ok('Tarjeta de contacto = inventario', cl == [f['name'] for f in D['contact_fields']], cl)
        await go(pg, 'base'); await pg.click('[id="f-1893368"]')
        mo = await pg.eval_on_selector_all('#pop li[data-i]', 'e=>e.map(x=>x.textContent)'); await pg.keyboard.press('Escape')
        ok('Motivo de cierre sin los 7 reservados al motor (18)', not set(D['motivos_reservados']) & set(mo) and len([m for m in mo if m != 'Elegir (vacío)']) == 18, len(mo))
        html = await pg.content()
        ok('Campos retirados no aparecen', not any(x in html for x in ['>AIS<', 'AI_score', 'Enganche Sekoop', 'Fecha asignacionv']))

        # 2. Filtros y buscador
        await go(pg, 'solicitud'); await pg.click('[data-filt=nuevos]')
        n = await pg.eval_on_selector_all('#lb > .row', 'e=>e.length'); exp = sum(1 for f in next(t for t in D['tabs'] if t['key'] == 'solicitud')['fields'] if f['estado'] == 'Nuevo')
        ok('Filtro «Nuevos»', n == exp, (n, exp))
        await pg.click('[data-filt=todos]'); await pg.fill('#q', 'fecha')
        hits = await pg.eval_on_selector_all('#lb > .row', 'e=>e.length'); exp = sum(1 for f in F.values() if 'fecha' in f['name'].lower())
        ok('Buscador en A y B', hits == exp, (hits, exp))
        ok('El buscador conserva el foco al escribir', await foc(pg) == 'q')
        await pg.fill('#q', 'zzzz'); ok('Estado «Sin resultados»', 'Sin resultados' in await pg.text_content('#lb'))
        await pg.click('[data-clearq]')
        await pg.focus('[data-lvl=A]'); await pg.keyboard.press('ArrowRight')
        ok('Selector de nivel con flechas', await pg.get_attribute('[data-lvl=B]', 'aria-checked') == 'true' and await foc(pg) != 'BODY')
        await go(pg, 'contacto')

        # 3. Selección, foco, guardar, historial, persistencia
        await go(pg, 'asignacion'); await pick(pg, 1866776, 'acosta ruiz')
        ok('APV elegido y foco en el control', (await pg.text_content('[id="f-1866776"]')).strip() == 'Acosta Ruiz Jaime' and await foc(pg) == 'f-1866776', await foc(pg))
        await go(pg, 'contacto'); await pg.fill('[id="f-CA-055"]', '11/12/2026 09:30'); await pg.press('[id="f-CA-055"]', 'Tab')
        await pg.click('[id="f-CA-059"]')
        ok('3 cambios pendientes', '3 cambios' in await pg.text_content('#saveTxt'), await pg.text_content('#saveTxt'))
        await pg.click('#saveBtn'); await pg.wait_for_timeout(1200)
        h = await pg.text_content('#hist')
        ok('Historial registra los 3 cambios', all(x in h for x in ['APV', 'Contacto humano manual - fecha', 'Llamada obligatoria (manual)']))
        await pg.reload(); await pg.wait_for_timeout(300); await go(pg, 'asignacion')
        ok('Persistencia tras recargar', (await pg.text_content('[id="f-1866776"]')).strip() == 'Acosta Ruiz Jaime')
        await go(pg, 'perfil'); await pick(pg, 1866774, 'march'); await pg.click('#cancelBtn')
        ok('Cancelar revierte', (await pg.text_content('[id="f-1866774"]')).strip() == 'Kicks')
        await go(pg, 'cierre'); await pg.fill('[id="f-1876421"]', '31/02/2026'); await pg.press('[id="f-1876421"]', 'Tab')
        ok('Fecha inválida marcada', 'formato' in await pg.text_content('[id="h-1876421"]'))
        await pg.click('#cancelBtn')

        # 4. Obligatorios del plan en cada etapa
        res = []
        for s in D['pipeline']['stages']:
            if s.get('lost') or s.get('won') or not s['required'] or s['name'] in ('Contactados', 'Perfilados'): continue
            await pg.click('#stbtn'); await pg.click(f"#pop li:has-text('{s['name']}')")
            await pg.click('#saveBtn'); await pg.wait_for_timeout(150)
            res.append((s['name'], await pg.is_visible('#save') and 'No se puede guardar' in (await pg.text_content('#toast'))))
            await pg.click('#cancelBtn')
        ok('Cada etapa con obligatorios vacíos bloquea Guardar (Asignados, Asistidos, Solicitud, Autorizados, Cierre)', all(x[1] for x in res) and len(res) == 5, res)
        # Asignada con sus 9 obligatorios -> motor sube Etapa máxima a 4
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Asignados')")
        await go(pg, 'perfil'); await pg.click('[id="f-1854514"]'); await pg.click("#pop li[data-i]:has-text('Credinissan')")
        await go(pg, 'perfil'); await pg.click('[id="f-1890483"]'); await pg.click("#pop li[data-i]:has-text('48')")
        for fid in ST['Asignados']['required'] + [1857626, 1890493]:
            f = F[fid]; tk = next(t for t in D['tabs'] if any(x['id'] == fid for x in t['fields']))
            await go(pg, tk['key'])
            if f['type'] in ('date', 'date_time'): await pg.fill(f'[id="f-{fid}"]', '11/12/2026'); await pg.press(f'[id="f-{fid}"]', 'Tab')
            elif f['type'] in ('numeric', 'text', 'textarea'):
                if not await pg.input_value(f'[id="f-{fid}"]'): await pg.fill(f'[id="f-{fid}"]', '50000' if f['type'] == 'numeric' else 'En 1 mes')
            elif fid == 1895422: await pg.click(f'[id="f-{fid}"]'); await pg.click("#pop li[data-i]:has-text('sin cita')")
            elif 'Elegir' in await pg.text_content(f'[id="f-{fid}"]'): await pg.click(f'[id="f-{fid}"]'); await pg.click('#pop li[data-i]:not(.blank)')
        await pg.click('#saveBtn'); await pg.wait_for_timeout(1300)
        ok('Asignados se guarda con sus obligatorios y perfil completo', 'Asignados' in await pg.text_content('#stbtn') and not await pg.is_visible('#save'), await pg.text_content('#toast'))
        ok('El motor calcula Perfil comercial → Completo al guardar (R120)', 'Perfil comercial → Completo' in await pg.text_content('#hist'))
        ok('Motor simulado: Etapa máxima → 4 Asignados', '4 Asignados' in await pg.text_content('#ind') and 'Motor (simulado)' in await pg.text_content('#hist'))

        # 5. Archivar con el catálogo v8
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Base cerrada')")
        ok('Diálogo de archivo', await pg.is_visible('#lossDlg'))
        await pg.click('#lossPick'); mo_ = await pg.eval_on_selector_all('#pop li', 'e=>e.map(x=>x.textContent)')
        ok('Desde Asignados no se ofrecen motivos de Descarte (§2.2, R15)', mo_ and not any(m.startswith('D - ') for m in mo_) and len(mo_) == 18 - sum(1 for m in D['motivos_asesor'] if m['base'] == 'Descarte'), len(mo_))
        await pg.click("#pop li:has-text('E - Comprará en más de 3 meses.')")
        ok('En espera pide «En espera de» y «Retomar el»', await pg.is_visible('#lossDe'))
        await pg.click('#lossOk'); ok('En espera bloquea sin datos', 'R138' in await pg.text_content('#lossErr'))
        await pg.fill('#lossDe', 'Que le entreguen su bono'); await pg.fill('#lossRet', '15/03/2027'); await pg.fill('#lossNote', 'Nota de <b>prueba</b>')
        await pg.click('#lossOk'); await pg.wait_for_timeout(150)
        ok('Foco regresa a la etapa', await foc(pg) == 'stbtn')
        await pg.click('#saveBtn'); await pg.wait_for_timeout(1300)
        ind = await pg.text_content('#ind'); h = await pg.text_content('#hist')
        ok('Archivado En espera: subestatus por el motor y fecha de retoma', 'Base cerradaEn espera' in ind.replace(' ', '') or 'En espera' in ind, ind)
        ok('Nota sin inyección de HTML', 'Nota de <b>prueba</b>' in h and await pg.evaluate("!document.querySelector('#hist li b b')"))
        await go(pg, 'base'); ok('Retomar el guardado con 9:00 por defecto', await pg.input_value('[id="f-CA-091"]') == '15/03/2027 09:00', await pg.input_value('[id="f-CA-091"]'))
        # reabrir
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Asistidos')")
        ok('Base cerrada solo se reabre en Contactados (R87)', 'R87' in await pg.text_content('#toast') and 'Base cerrada' in await pg.text_content('#stbtn'))
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Contactados')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(1300)
        await go(pg, 'base'); ok('Reabrir limpia Motivo de cierre, En espera de y Retomar el (R129)', 'Elegir' in await pg.text_content('[id="f-1893368"]') and await pg.input_value('[id="f-CA-090"]') == '' and await pg.input_value('[id="f-CA-091"]') == '')
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Base cerrada')"); await pg.click('#lossPick')
        mo2 = await pg.eval_on_selector_all('#pop li', 'e=>e.map(x=>x.textContent)'); await pg.keyboard.press('Escape'); await pg.click('#lossCancel')
        ok('Reabierto en Contactados con etapa máxima 4: sin motivos de Descarte (§2.2, R136)', mo2 and not any(m.startswith('D - ') for m in mo2), len(mo2))
        ok('Reabrir: motor marca Reactivado, limpia subestatus y conserva la etapa máxima', 'Reabierto en Contactados' in await pg.text_content('#hist') and 'Base cerrada' not in await pg.text_content('#ind') and '4 Asignados' in await pg.text_content('#ind'))

        # 5b. Correcciones de la iteración 1
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Base cerrada')"); await pg.click('#lossPick'); await pg.click("#pop li:has-text('E - Comprará en más de 3 meses.')")
        await pg.fill('#lossDe', 'x'); await pg.fill('#lossRet', '01/01/2020'); await pg.click('#lossOk')
        ok('Retomar el en el pasado se rechaza (R138)', 'futura' in await pg.text_content('#lossErr')); await pg.click('#lossCancel')
        await go(pg, 'contacto'); await pg.click('[id="f-1865916"]'); await pg.click('#pop li.blank'); await pg.click('#saveBtn'); await pg.wait_for_timeout(150)
        ok('Vaciar un obligatorio de la etapa actual bloquea Guardar', await pg.is_visible('#save') and 'No se puede guardar' in await pg.text_content('#toast')); await pg.click('#cancelBtn')
        await go(pg, 'contacto'); await pg.fill('[id="c0-CA-040_2"]', '99/99/9999'); await pg.press('[id="c0-CA-040_2"]', 'Tab')
        ok('Fecha inválida del contacto marcada', 'formato' in await pg.text_content('[id="c0-CA-040_2-h"]'))
        await pg.click('#saveBtn'); await pg.wait_for_timeout(150); ok('No guarda fecha inválida del contacto', await pg.is_visible('#save')); await pg.click('#cancelBtn')
        await pg.fill('#q', 'telefono'); ok('Buscador ignora acentos', int((await pg.text_content('#lb .cnt')).split()[0]) > 0); await pg.fill('#q', '')
        ok('Las marcas no son paradas de Tab', await pg.evaluate("[...document.querySelectorAll('.est')].every(e=>e.tabIndex<0)"))
        await go(pg, 'base')
        await pg.evaluate("()=>{const n=document.querySelector('[data-nat=\"CA-091\"]'); n.value='2020-01-01T10:00'; n.dispatchEvent(new Event('change',{bubbles:true}))}")
        ok('Retomar el por el calendario nativo en el pasado se rechaza', 'futura' in await pg.text_content('[id="h-CA-091"]') and await pg.is_visible('#save'))
        await pg.click('#saveBtn'); await pg.wait_for_timeout(150); ok('No guarda Retomar el pasado (calendario)', await pg.is_visible('#save')); await pg.click('#cancelBtn')
        await pg.evaluate("()=>{const n=document.querySelector('[data-nat=\"CA-091\"]'); n.value='2030-05-02T11:15'; n.dispatchEvent(new Event('change',{bubbles:true}))}")
        ok('Retomar el futuro por el calendario se acepta', await pg.input_value('[id="f-CA-091"]') == '02/05/2030 11:15'); await pg.click('#cancelBtn')
        await go(pg, 'contacto')
        ok('Casilla del contacto «candado solo de este lead» es interruptor', await pg.get_attribute('[id="c0-CA-040_3"]', 'role') == 'switch')
        await pg.click('[id="c0-CA-040_3"]'); ok('La casilla del contacto cambia y queda pendiente', await pg.get_attribute('[id="c0-CA-040_3"]', 'aria-checked') == 'true' and await pg.is_visible('#save'))
        await pg.click('#cancelBtn')
        await pg.focus('[id="f-1866500"]')
        fi = await pg.evaluate("()=>{const f=document.querySelector('#finfo'), a=document.activeElement.getBoundingClientRect(), b=f.getBoundingClientRect(); return {txt:f.textContent, cover: !(a.bottom<=b.top||a.top>=b.bottom)}}")
        ok('Detalle del campo con el foco, sin tapar el campo', fi['txt'].startswith('Origen:') and not fi['cover'], fi)
        ok('Detalle ligado al control para lector de pantalla', 't-1866500' in (await pg.get_attribute('[id="f-1866500"]', 'aria-describedby') or ''))
        h0 = await pg.evaluate("document.querySelector('.foot').offsetHeight"); await pg.focus('#q'); h1 = await pg.evaluate("document.querySelector('.foot').offsetHeight")
        ok('El pie no cambia de alto al entrar o salir de un campo (V-20: sin saltos que tapen controles)', h0 == h1, (h0, h1))
        ok('Fuera de un campo el detalle vuelve al texto de ayuda', 'entra a un campo' in await pg.text_content('#finfo'))
        for w in (320, 1280):
            await pg.set_viewport_size({'width': w, 'height': 800}); await go(pg, 'perfil'); await pg.focus('[id="f-1857626"]')
            fit = await pg.evaluate("()=>{const f=document.querySelector('#finfo'); f.scrollTop=1e6; return f.scrollHeight<=f.clientHeight+1 || f.scrollTop>0}")
            ok(f'Detalle completo legible a {w}px (cabe o se desplaza dentro de la franja)', fit)
        await pg.set_viewport_size({'width': 1280, 'height': 900})
        await go(pg, 'perfil'); worst = 0; await pg.focus('[id="f-1866774"]')
        for _ in range(12):
            await pg.keyboard.press('Tab')
            worst = max(worst, await pg.evaluate("()=>{const a=document.activeElement.getBoundingClientRect(), b=document.querySelector('.foot').getBoundingClientRect(); return Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top))}"))
        ok('Con Tab, el pie nunca tapa el campo enfocado', worst == 0, worst)
        await go(pg, 'contacto')
        ok('Contacto: detalle ligado al control (V-22)', 'ct0-1896320' in (await pg.get_attribute('[id="c0-1896320"]', 'aria-describedby') or ''))
        await pg.click('[id="c0-CA-040_3"]'); await pg.click('#saveBtn'); await pg.wait_for_timeout(1200)
        ok('Historial muestra «Sí» en la casilla del contacto (V-21)', 'No → Sí' in (await pg.text_content('#hist')).replace('vacío','No') or '→ Sí' in await pg.text_content('#hist'))
        ok('Campaña y Lead ID sin «quién escribe» inventado', F[1882691]['quien'] == 'No definido en el plan' and F[1892485]['quien'] == 'No definido en el plan')
        ok('Candado del lead en nivel B', next(t['nivel'] for t in D['tabs'] if any(f['id'] == 'CA-041' for f in t['fields'])) == 'B')
        ok('Campaña y Lead ID (conservados por el plan) presentes', 1882691 in F and 1892485 in F)

        # 5c. Reglas de etapas del nuevo funnel
        await pg.evaluate("localStorage.removeItem('ai-panel-lead-nuevo-funnel-v2')"); await pg.reload(); await pg.wait_for_timeout(300)
        ok('Barra de avance con 8 etapas del modelo', await pg.eval_on_selector_all('#prog i', 'e=>e.length') == 8 and await pg.eval_on_selector_all('#prog i.on', 'e=>e.length') == 2)
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Totales')")
        ok('No se regresa de etapa (R50)', 'R50' in await pg.text_content('#toast') and 'Contactados' in await pg.text_content('#stbtn'))
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Perfilados')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(200)
        ok('«Sin definir» en forma de compra no cuenta para Perfilados (H12)', 'Tipo Operación' in await pg.text_content('#toast') and await pg.is_visible('#save'))
        await pg.click('#cancelBtn')
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Reportado')")
        ok('Reportado solo desde Cierre (R2, R5)', 'Cierre' in await pg.text_content('#toast') and 'Contactados' in await pg.text_content('#stbtn'))
        await go(pg, 'perfil'); await pg.click('[id="f-1854514"]'); await pg.click("#pop li[data-i]:has-text('Credinissan')")
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Perfilados')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(1300)
        ok('Contactados → Perfilados se guarda', 'Perfilados' in await pg.text_content('#stbtn') and not await pg.is_visible('#save') and '3 Perfilados' in await pg.text_content('#ind'))
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Asistidos')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(200)
        t_ = await pg.text_content('#toast')
        ok('Brincar a Asistidos pide lo de Asignados y el perfil completo (R131, R120)', 'APV' in t_ and 'Plazo' in t_ and 'R120' in t_, t_)
        await pg.click('#cancelBtn')
        await go(pg, 'asignacion'); await pg.click('[id="f-1895422"]'); await pg.click("#pop li[data-i]:has-text('con cita')")
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Asignados')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(200)
        t_ = await pg.text_content('#toast')
        ok('Con «Asignado con cita», Asignados pide los datos de la cita (ACE del plan)', 'Fecha y hora de Cita' in t_ and 'Estatus citado' in t_, t_)
        await pg.click('#cancelBtn')
        await go(pg, 'perfil'); await pg.click('[id="f-1854514"]'); await pg.click("#pop li[data-i]:has-text('Contado')"); await pg.fill('[id="f-1890493"]', 'Esta semana')
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Asignados')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(200)
        t_ = await pg.text_content('#toast')
        ok('En contado no se piden enganche ni plazo (default H4)', 'Plazo' not in t_ and 'Enganche' not in t_, t_)
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Solicitud')")
        ok('El contado no entra a Solicitud (R6, R102)', 'Solicitud' in await pg.text_content('#toast') and 'R6' in await pg.text_content('#toast'))
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Autorizados')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(200)
        ok('En contado, Autorizados pide «Contado - pago o apartado validado» (R102)', 'Contado - pago o apartado validado' in await pg.text_content('#toast'))
        await pg.click('#cancelBtn')
        # E-11: Solicitud y luego contado no se guarda
        await go(pg, 'perfil'); await pg.click('[id="f-1854514"]'); await pg.click("#pop li[data-i]:has-text('Credinissan')")
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Solicitud')")
        await go(pg, 'perfil'); await pg.click('[id="f-1854514"]'); await pg.click("#pop li[data-i]:has-text('Contado')")
        await pg.click('#saveBtn'); await pg.wait_for_timeout(200)
        ok('Solicitud con forma de compra Contado no se guarda (R6)', await pg.is_visible('#save') and 'R6' in await pg.text_content('#toast'), await pg.text_content('#toast'))
        await pg.click('#cancelBtn')
        # E-04: con cita y perfil incompleto sí se asigna, con marca
        await go(pg, 'perfil'); await pg.click('[id="f-1854514"]'); await pg.click("#pop li[data-i]:has-text('Credinissan')")
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Asignados')")
        await go(pg, 'asignacion'); await pg.click('[id="f-1895422"]'); await pg.click("#pop li[data-i]:has-text('con cita')")
        for fid in ST['Asignados']['required'] + ST['Asignados']['required_if']['fields']:
            f = F[fid]; tk = next(t for t in D['tabs'] if any(x['id'] == fid for x in t['fields'])); await go(pg, tk['key'])
            if f['type'] in ('date', 'date_time'): await pg.fill(f'[id="f-{fid}"]', '20/12/2026 10:00' if f['type'] == 'date_time' else '11/12/2026'); await pg.press(f'[id="f-{fid}"]', 'Tab')
            elif 'Elegir' in await pg.text_content(f'[id="f-{fid}"]'): await pg.click(f'[id="f-{fid}"]'); await pg.click('#pop li[data-i]:not(.blank)')
        await pg.click('#saveBtn'); await pg.wait_for_timeout(1300)
        ok('Con cita se asigna aunque el perfil esté incompleto, con marca (H4 default A)', 'Asignados' in await pg.text_content('#stbtn') and not await pg.is_visible('#save') and 'perfil incompleto' in await pg.text_content('#hist'), await pg.text_content('#toast'))
        await go(pg, 'contacto')

        # E-12: en Perfilados no se puede volver a «Sin definir»
        await go(pg, 'perfil'); await pg.click('[id="f-1854514"]'); await pg.click("#pop li[data-i]:has-text('Sin definir')"); await pg.click('#saveBtn'); await pg.wait_for_timeout(200)
        ok('En una etapa ≥ Perfilados no se guarda «Sin definir» en forma de compra (H12)', await pg.is_visible('#save') and 'Sin definir' in await pg.text_content('#toast'))
        await pg.click('#cancelBtn'); await go(pg, 'contacto')

        # E-14: ejemplo 2 sin proceso comercial -> Descarte
        await pg.click('#kebab'); await pg.click("#pop li:has-text('Ejemplo 2')"); await pg.wait_for_timeout(200)
        ok('Ejemplo 2 cargado en Totales', 'Totales' in await pg.text_content('#stbtn'))
        await pg.click('#stbtn'); await pg.click("#pop li:has-text('Base cerrada')"); await pg.click('#lossPick')
        mo3 = await pg.eval_on_selector_all('#pop li', 'e=>e.map(x=>x.textContent)'); dsc = [m for m in mo3 if m.startswith('D - ')]
        ok('Sin proceso comercial se ofrecen los motivos de Descarte', len(dsc) == sum(1 for m in D['motivos_asesor'] if m['base'] == 'Descarte'), len(dsc))
        await pg.click(f"#pop li:has-text('{dsc[0]}')"); await pg.click('#lossOk'); await pg.wait_for_timeout(100); await pg.click('#saveBtn'); await pg.wait_for_timeout(1300)
        ind = await pg.text_content('#ind')
        ok('Descarte: subestatus Descarte y Gestionable = No (motor)', 'Descarte' in ind and 'GestionableNo' in ind.replace(' ', ''), ind)
        await pg.click('#kebab'); await pg.click("#pop li:has-text('Restablecer ejemplo')"); await pg.click("#pop li:has-text('Confirmar')"); await pg.wait_for_timeout(200)

        # 6. Contacto y Salesforce
        await go(pg, 'contacto'); await pg.click('[data-addct]'); await pg.fill('#cn1', 'Segundo contacto'); await pg.click('#saveBtn'); await pg.wait_for_timeout(1200)
        ok('Agregar contacto queda en historial', 'Contacto agregado' in await pg.text_content('#hist'))
        await go(pg, 'salesforce'); ok('Salesforce marcado fuera del plan', 'después del plan' in await pg.text_content('#lb'))
        ok('Sin errores de consola', not errs, errs)

        # 7. Fecha con navegador en inglés
        en = await b.new_context(locale='en-US'); ep = await en.new_page(); await ep.goto(URL); await ep.wait_for_timeout(300)
        await ep.fill('[id="f-CA-055"]', '11/12/2026 09:30'); await ep.press('[id="f-CA-055"]', 'Tab')
        ok('Fechas dd/mm/aaaa con navegador en-US', await ep.input_value('[id="f-CA-055"]') == '11/12/2026 09:30'); await en.close()

        # 8. Cuatro combinaciones: logo y contraste (incluye marcas y chips)
        for brand in ['aids', 'gaa']:
            for theme in ['light', 'dark']:
                await pg.evaluate("([b,t])=>{localStorage.setItem('ai-entregable-pref',JSON.stringify({brand:b,theme:t}))}", [brand, theme])
                await pg.reload(); await pg.wait_for_timeout(250)
                ok(f'Logo oficial {brand}/{theme}', await pg.get_attribute('[data-logo]', 'src') == LOGO[f'{brand}_{theme}'])
                cols = await pg.evaluate("""()=>{const P=s=>{const m=s.match(/[\\d.]+/g).map(Number); return [m[0],m[1],m[2],m.length>3?m[3]:1]};
                  const mix=(a,b)=>[0,1,2].map(i=>a[i]*a[3]+b[i]*(1-a[3]));
                  const bg=e=>{const st=[]; while(e){const c=P(getComputedStyle(e).backgroundColor); if(c[3]>0) st.push(c); if(c[3]>=1) break; e=e.parentElement} let base=[255,255,255]; if(st.length&&st[st.length-1][3]>=1) base=st.pop().slice(0,3); for(let i=st.length-1;i>=0;i--) base=mix(st[i],base); return base};
                  const nav=document.documentElement.dataset.brand==='gaa'?[10,10,10]:[81,54,141];
                  const sel=['.row .lab','.est-existe','.est-nuevo','.est-modificar','.est-nativo','.chip','.chip[aria-pressed=true]','.lvl button[aria-checked=true]','.cnt','.tabdesc','.badge','.btn.pri'];
                  const out=sel.map(s=>{const e=document.querySelector(s); return e?[s,P(getComputedStyle(e).color).slice(0,3),bg(e)]:null}).filter(Boolean);
                  const i=document.querySelector('.ind span'); out.push(['.ind span',P(getComputedStyle(i).color).slice(0,3),mix(P(getComputedStyle(i).backgroundColor),nav)]); return out}""")
                low = [(s, round(ratio(c, bg), 2)) for s, c, bg in cols if ratio(c, bg) < 4.5]
                ok(f'Contraste ≥ 4.5:1 {brand}/{theme}', not low, low)
                await pg.screenshot(path=os.path.join(AQUI, f's_{brand}_{theme}.png'))

        # 9. Móvil
        for w in [320, 360, 390]:
            m = await b.new_context(viewport={'width': w, 'height': 800}, locale='es-MX', device_scale_factor=2); mp = await m.new_page()
            await mp.goto(URL); await mp.wait_for_timeout(300)
            r = await mp.evaluate("""()=>{const bad=[...document.querySelectorAll('.top *, .lh *, .lb *')].filter(e=>e.offsetParent && !e.closest('.tabs')).filter(e=>e.getBoundingClientRect().right>innerWidth+0.5).map(e=>e.className||e.tagName); const n=document.querySelector('#lname'); return {bad:bad.slice(0,5), fits:n.scrollWidth<=n.clientWidth}}""")
            ok(f'Móvil {w}px sin desbordes', not r['bad'] and r['fits'], r)
            if w == 360: await mp.screenshot(path=os.path.join(AQUI, 's_mobile.png'), full_page=False)
            await m.close()
        await b.close()

asyncio.run(main())
for n, c, e in R: print(('PASA ' if c else 'FALLA'), n, '' if c else e)
print(f"{sum(c for _, c, _ in R)} / {len(R)} · Chromium headless {VER} (Playwright) · es-MX y en-US · fuentes de Google sin cargar (sin red)")
