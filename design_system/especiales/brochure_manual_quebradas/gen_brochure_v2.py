"""Brochure A5 tiro y retiro — Manual de Quebradas — V2 visual (menos texto). Uso: python3 gen_brochure_v2.py [bleed_mm]"""
import sys, base64, math
from pathlib import Path
R = Path('/home/user/idiem-content-system')
sys.path.insert(0, str(R / 'design_system')); sys.path.insert(0, str(R / 'src'))
from brand_fonts import FONT_CSS
from gen_webinar_card import LOGO, ESLOGAN

B = Path(__file__).resolve().parent
A = B / 'a'
BLEED = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0


def u(name, mime='image/jpeg'):
    return f"data:{mime};base64," + base64.b64encode((A / name).read_bytes()).decode()


IMG = {k: u(k + '.jpg') for k in ['bomberos', 'quebrada_aerea', 'valle', 'quebrada_dron', 'mapa', 'doh']}
ILU = u('ilustracion_crop.png', 'image/png')

# ---------- diagrama circular (texto del mockup del cliente) ----------
SEG = [
    "Geología y Geomorfología, Susceptibilidad de Generación de Aluviones, Hidrología, Meteorología",
    "Identificar potencial aluvional de la quebrada",
    "Aluvión de Diseño",
    "Zonificación de la Amenaza",
    "Desarrollo de estrategias de mitigación: bases de diseño, especificaciones técnicas y planos tipo",
]


def ring():
    """Ciclo metodológico: anillo de marca (trazo rojo grueso) con 5 nodos numerados y textos afuera."""
    W, H = 84.0, 44.0; cx, cy, r, t = 42.0, 27.0, 14.6, 3.4
    parts = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e2281e" stroke-width="{t}"/>']
    for i in range(5):  # chevrons blancos entre nodos, sentido horario
        a = math.radians(-90 + 36 + 72 * i)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        tg = a + math.pi / 2
        for sgn in (1, -1):
            ang = tg + math.pi + sgn * math.radians(42)
            parts.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x+1.5*math.cos(ang):.2f}" y2="{y+1.5*math.sin(ang):.2f}" '
                         f'stroke="#fff" stroke-width=".7" stroke-linecap="round"/>')
    nodes, labels = [], []
    # (ángulo, ancla del texto) ancla: top | left | right
    spec = [(-90, 'top'), (-18, 'left'), (54, 'left'), (126, 'right'), (198, 'right')]
    for i, ((deg, anc), txt) in enumerate(zip(spec, SEG)):
        a = math.radians(deg); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.3" fill="#fff" stroke="#2f3030" stroke-width=".6"/>')
        nodes.append(f'<div class="nn" style="left:{x-3.3:.2f}mm;top:{y-3.3:.2f}mm">{i+1}</div>')
        if anc == 'top':
            st = f'left:{x-34:.2f}mm;width:68mm;top:{y-4.4:.2f}mm;transform:translateY(-100%);text-align:center'
        elif anc == 'left':
            yy = y if deg < 0 else y + 2.2
            st = f'left:{x+5:.2f}mm;width:{W-x-5:.2f}mm;top:{yy:.2f}mm;transform:translateY(-50%);text-align:left'
        else:
            yy = y if deg > 180 else y + 2.2
            st = f'left:0;width:{x-5:.2f}mm;top:{yy:.2f}mm;transform:translateY(-50%);text-align:right'
        labels.append(f'<div class="rl" style="{st}">{txt}</div>')
    return (f'<div class="ring" style="width:{W}mm;height:{H}mm"><svg viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">'
            + ''.join(parts) + '</svg>' + ''.join(nodes) + ''.join(labels)
            + f'<div class="rc" style="left:{cx-11}mm;top:{cy-6}mm;width:22mm;height:12mm">Manual de<br>Quebradas</div></div>')


def header(photos, slogan=True):
    imgs = ''.join(f'<div class="hp" style="background-image:url({IMG[p]});background-position:{pos}"></div>' for p, pos in photos)
    s = f'<img class="eslogan" src="{ESLOGAN}" alt="Elige bien. Elige idiem.">' if slogan else ''
    return (f'<div class="hdr"><div class="hphotos">{imgs}</div><div class="hgrad"></div></div>{s}'
            f'<div class="logos-top"><img class="doh" src="{IMG["doh"]}" alt="Dirección de Obras Hidráulicas">'
            f'<div class="tsep"></div><img class="logo" src="{LOGO}" alt="idiem"></div>')


b = BLEED
CSS = f"""{FONT_CSS}
@page{{size:{148+2*b}mm {210+2*b}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#2f3030;font-family:Montserrat,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.sheet{{width:{148+2*b}mm;height:{210+2*b}mm;overflow:hidden;position:relative;background:#2f3030;color:#fff;break-after:page}}
.sheet:last-child{{break-after:auto}}
.page{{position:absolute;left:{b}mm;top:{b}mm;width:148mm;height:210mm}}
.hdr{{position:absolute;left:-{b}mm;right:-{b}mm;top:-{b}mm;height:{47+b}mm}}
.hphotos{{position:absolute;inset:0;display:flex;gap:.8mm;background:#2f3030}}
.hp{{flex:1;background-size:cover}}
.hgrad{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,22,23,.72) 0%,rgba(20,22,23,.10) 32%,rgba(20,22,23,.15) 55%,rgba(47,48,48,.92) 86%,#2f3030 100%)}}
.eslogan{{position:absolute;left:9mm;top:8.5mm;width:36mm}}
.logos-top{{position:absolute;right:9mm;top:6mm;display:flex;align-items:center;gap:3.2mm}}
.doh{{height:13mm;display:block}} .logo{{width:20mm;display:block}}
.tsep{{width:.3mm;height:9mm;background:rgba(255,255,255,.6)}}
.body{{position:absolute;left:9mm;right:9mm;top:26mm}}
.bar{{width:11mm;height:1.2mm;background:#e2281e;margin-bottom:2mm}}
h1{{font-weight:800;font-size:20pt;line-height:1.02;letter-spacing:-.01em;text-transform:uppercase;text-shadow:0 .5mm 3mm rgba(0,0,0,.5)}}
.h1sub{{font-weight:700;font-size:9.5pt;text-transform:uppercase;margin-top:1mm;letter-spacing:.01em}}
p,li{{font-size:6.7pt;line-height:1.32;font-weight:400}}
b,strong{{font-weight:700}}
.obj{{background:#e2281e;border-radius:2.2mm;padding:1.8mm 3.2mm;margin-top:2.6mm}}
.kick{{font-weight:800;font-size:7.6pt;text-transform:uppercase;letter-spacing:.04em;margin-bottom:1mm}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:4.5mm;margin-top:2.4mm}}
.col .kick{{border-bottom:.35mm solid #e2281e;padding-bottom:.8mm;margin-bottom:1.1mm}}
.sec{{display:flex;align-items:center;gap:2.4mm;margin-top:2.6mm;margin-bottom:1.6mm}}
.sec span{{font-weight:800;font-size:8.6pt;text-transform:uppercase;white-space:nowrap}}
.sec i{{flex:1;height:.35mm;background:rgba(255,255,255,.35)}}
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:3mm}}
.card{{background:#fff;color:#2f3030;border-radius:2.2mm;padding:2mm 2.6mm 2.2mm;border-top:1.1mm solid #e2281e;position:relative}}
.card h3{{font-weight:800;font-size:7.4pt;text-transform:uppercase;color:#e2281e;margin-bottom:1.1mm}}
.card h4{{font-weight:700;font-size:6.4pt;margin:1.1mm 0 .3mm;color:#2f3030}}
.card p,.card li{{font-size:5.95pt;line-height:1.27}}
.card ul{{list-style:none}}
.card li{{position:relative;padding-left:2.6mm}}
.card li::before{{content:"";position:absolute;left:0;top:.9mm;width:1.3mm;height:1.3mm;border-radius:50%;background:#e2281e}}
.vol .iluw{{display:block;border:0;padding:0;margin-top:1mm;background:#fff;border-radius:2mm;overflow:hidden}}
.ilu{{display:block;width:100%;mix-blend-mode:multiply}}
.cilu{{margin-top:1.6mm}}
.estr{{display:grid;grid-template-columns:42mm 1fr;gap:4mm;align-items:start}}
.vol{{display:flex;flex-direction:column;gap:1.8mm;margin-top:2.6mm}}
.vol .sec2{{border:0;padding:0;margin:0 0 .6mm;display:block}} .vol .sec2 span{{white-space:normal;line-height:1.2;display:block}}
.vol .sec2::after{{content:'';display:block;width:11mm;height:.8mm;background:#e2281e;margin-top:1.6mm}}
.vol .vi{{border-left:1mm solid #e2281e;padding-left:2.4mm}}
.vol .vi b{{display:block;color:#e2281e;font-weight:800;font-size:6.2pt;letter-spacing:.06em;text-transform:uppercase}}
.vol .vi span{{display:block;font-size:7.8pt;font-weight:600;line-height:1.2}}
.ring{{position:relative;margin-top:1.2mm}}
.ring svg{{position:absolute;left:0;top:0}}
.nn{{position:absolute;width:6.6mm;height:6.6mm;display:flex;align-items:center;justify-content:center;color:#e2281e;font-weight:800;font-size:8.5pt}}
.rl{{position:absolute;color:#fff;font-weight:600;font-size:6.3pt;line-height:1.25}}
.rc{{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-weight:800;font-size:7.6pt;line-height:1.12;text-transform:uppercase;letter-spacing:.01em}}
/* página 2 */
.intro{{font-size:7.4pt;line-height:1.38;margin-top:2.2mm;color:rgba(255,255,255,.92)}}
.steps{{margin-top:2.4mm;display:flex;flex-direction:column}}
.step{{display:grid;grid-template-columns:10mm 1fr;gap:3mm;padding:1.9mm 0;border-bottom:.3mm solid rgba(255,255,255,.22)}}
.step:last-child{{border-bottom:0}}
.num{{background:#e2281e;border-radius:1.8mm;height:8.5mm;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:11pt}}
.step h3{{font-weight:800;font-size:8.2pt;margin-bottom:.5mm}}
.step p{{font-size:6.7pt;color:rgba(255,255,255,.88)}}
.tall{{background:#fff;color:#2f3030;border-radius:2.2mm;margin-top:2.6mm;padding:2.6mm 3.2mm 2.8mm;display:grid;grid-template-columns:1fr 30mm;gap:3.4mm;align-items:stretch}}
.tall .kick{{color:#2f3030;font-size:8.4pt;margin-bottom:2mm}}
.tw{{display:grid;grid-template-columns:1fr 1fr;gap:3mm}}
.tw div{{border-left:.9mm solid #e2281e;padding-left:2.2mm}}
.tw .tn{{color:#e2281e;font-weight:800;font-size:8.4pt;text-transform:uppercase}}
.tw h4{{font-weight:700;font-size:7.6pt;margin:.4mm 0 .8mm}}
.tw p{{font-size:6.8pt;line-height:1.34}}
.cupos{{background:#e2281e;color:#fff;border-radius:2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:2mm}}
.cupos b{{font-size:24pt;font-weight:800;line-height:1}}
.cupos span{{font-size:7.4pt;font-weight:700;text-transform:uppercase;line-height:1.2;margin-top:1mm}}
.mapa{{margin-top:3.4mm;display:grid;grid-template-columns:58mm 1fr;gap:3.6mm;align-items:center}}
.mapa img{{width:100%;border-radius:2mm;display:block}}
.h1b{{font-size:17.5pt}}
.cta{{font-weight:800;font-size:13.5pt;line-height:1.2}}
.cta em{{font-style:normal;color:#e2281e}}
"""


# ======================= V2: versión visual =======================
def ico(d, sw=1.7):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{d}</svg>')


I_RAIN = ico('<path d="M7 14.5a4 4 0 1 1 .9-7.9A5 5 0 0 1 17.6 7.6 3.5 3.5 0 1 1 17 14.5z"/><path d="M8.5 17.5l-1 2.5M12.5 17.5l-1 2.5M16.5 17.5l-1 2.5"/>')
I_BASIN = ico('<path d="M2.5 19.5l6-10 4 5.5 3-4 6 8.5z"/><path d="M8.5 9.5l1.6-2.6"/>')
I_BAN = ico('<circle cx="12" cy="12" r="8.5"/><path d="M6 6l12 12"/>')
I_BOOK = ico('<path d="M3.5 5h6a2.5 2.5 0 0 1 2.5 2.5V20a2 2 0 0 0-2-2H3.5zM20.5 5h-6A2.5 2.5 0 0 0 12 7.5V20a2 2 0 0 1 2-2h6.5z"/>')
I_CHAT = ico('<path d="M3.5 4.5h12v8.5H8.5l-4 3v-3h-1z"/><path d="M18.5 8.5h2v8.5h-1v3l-4-3h-4.5v-2"/>')
I_USERS = ico('<circle cx="9" cy="8" r="3.2"/><path d="M3 19.5a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.6"/><path d="M15.5 14.2a5 5 0 0 1 6 5.3"/>')

CSS2 = """
.v2 h1{font-size:21pt}
.lead{font-size:8.2pt;line-height:1.34;font-weight:500;margin-top:1.8mm;border-left:1.2mm solid #e2281e;padding-left:3mm}
.lead b{font-weight:800}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:2.4mm;margin-top:2.6mm}
.tile{background:rgba(255,255,255,.07);border-radius:2.4mm;padding:2.2mm 2.4mm 2.4mm;display:grid;grid-template-columns:6.4mm 1fr;column-gap:2mm;row-gap:.8mm;align-items:center}
.tile .tt,.tile .ts{grid-column:1 / -1}
.tile .ic{width:6.4mm;height:6.4mm;border-radius:50%;background:#e2281e;color:#fff;display:flex;align-items:center;justify-content:center}
.tile .ic svg{width:4.2mm;height:4.2mm}
.tile .tk{font-size:6pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#e2281e}
.tile .tt{font-size:9pt;font-weight:800;line-height:1.12}
.tile .ts{font-size:6.8pt;line-height:1.28;color:rgba(255,255,255,.85)}
.defs{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.def{background:#fff;color:#2f3030;border-radius:2.4mm;overflow:hidden;display:flex;flex-direction:column}
.def .ph{height:12mm;background-size:cover;background-position:50% 55%}
.def .ilub{height:12mm;background:#fff;display:flex;align-items:center;justify-content:center;padding:0 2mm}
.def .ilub img{width:100%;mix-blend-mode:multiply}
.def .in{padding:2mm 2.6mm 2.4mm;border-top:1.1mm solid #e2281e;flex:1}
.def h3{font-weight:800;font-size:8.2pt;text-transform:uppercase;color:#e2281e}
.def .dd{font-size:6.9pt;line-height:1.28;margin:.6mm 0 1.4mm;font-weight:500}
.mini{display:grid;grid-template-columns:1fr 1fr;gap:1.4mm}
.mini div{background:#f1f1f1;border-radius:1.6mm;padding:1.1mm 1.6mm}
.mini b{display:block;font-size:6.9pt;font-weight:800;line-height:1.15}
.mini .full{grid-column:1 / -1}
.mini span{display:block;font-size:5.9pt;line-height:1.22;color:#55595a;margin-top:.3mm}
.big{display:flex;align-items:center;gap:2.2mm;background:#2f3030;color:#fff;border-radius:1.6mm;padding:1.3mm 2.2mm;margin-bottom:1.4mm}
.big b{font-size:14pt;font-weight:800;color:#fff;white-space:nowrap;line-height:1}
.big b i{font-style:normal;color:#e2281e}
.big span{font-size:6.1pt;line-height:1.22}
/* página 2 */
.tl{position:relative;display:grid;grid-template-columns:repeat(5,1fr);gap:1.8mm;margin-top:6.5mm;margin-bottom:4mm}
.tl::before{content:"";position:absolute;left:10%;right:10%;top:5mm;height:.9mm;background:#e2281e}
.tl .st{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center}
.tl .nd{width:10mm;height:10mm;border-radius:50%;background:#fff;color:#e2281e;border:1mm solid #e2281e;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:10pt;position:relative;z-index:1}
.tl h3{font-size:7.8pt;font-weight:800;line-height:1.15;margin-top:2mm;min-height:6mm}
.tl p{font-size:6.8pt;line-height:1.28;color:rgba(255,255,255,.85);margin-top:1mm}
.who{display:flex;align-items:center;gap:2.6mm;margin-top:3mm;background:rgba(255,255,255,.07);border-radius:2.4mm;padding:2.2mm 3mm}
.who .ic{width:8mm;height:8mm;flex:none;border-radius:50%;background:#e2281e;display:flex;align-items:center;justify-content:center}
.who .ic svg{width:5mm;height:5mm}
.who p{font-size:7.6pt;line-height:1.3;font-weight:500}
.tw2{display:grid;grid-template-columns:1fr 1fr 30mm;gap:2.6mm;margin-top:3mm}
.tc{background:#fff;color:#2f3030;border-radius:2.4mm;padding:3.2mm 3.2mm;display:flex;flex-direction:column;gap:1mm}
.tc .ic{width:8mm;height:8mm;border-radius:50%;background:#e2281e;color:#fff;display:flex;align-items:center;justify-content:center}
.tc .ic svg{width:5mm;height:5mm}
.tc .tn{color:#e2281e;font-weight:800;font-size:6.6pt;letter-spacing:.08em;text-transform:uppercase;margin-top:.6mm}
.tc h4{font-weight:800;font-size:8.6pt;line-height:1.15}
.tc p{font-size:7.2pt;line-height:1.28}
.cup{background:#e2281e;border-radius:2.4mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.cup b{font-size:30pt;font-weight:800;line-height:.95}
.cup span{font-size:7.6pt;font-weight:800;text-transform:uppercase;line-height:1.15;margin-top:1.2mm}
.fin{display:grid;grid-template-columns:70mm 1fr;gap:4.5mm;align-items:center;margin-top:6mm}
.fin img{width:100%;border-radius:2.4mm;display:block}
.fin .cta{font-size:15pt}
"""

P1 = f"""<div class="sheet v2"><div class="page">
{header([('quebrada_aerea', '50% 45%'), ('quebrada_dron', '50% 60%'), ('bomberos', '40% 60%')])}
<div class="body">
 <div class="bar"></div>
 <h1>Manual de Quebradas</h1>
 <div class="h1sub">Para el estudio de aluviones</div>
 <p class="lead">Criterios, metodologías y planos tipo para <b>determinar la amenaza aluvional</b> y <b>diseñar estrategias de mitigación</b> en los estudios de quebradas de la Dirección de Obras Hidráulicas.</p>
 <div class="tiles">
  <div class="tile"><div class="ic">{I_RAIN}</div><div class="tk">Se enfoca en</div><div class="tt">Aluviones de origen pluvial</div><div class="ts">La gran mayoría de los eventos registrados en el país.</div></div>
  <div class="tile"><div class="ic">{I_BASIN}</div><div class="tk">Se aplica a</div><div class="tt">Quebradas con potencial aluvional</div><div class="ts">Principalmente en cuencas menores a ~30 km²; en mayores, por subcuencas.</div></div>
  <div class="tile"><div class="ic">{I_BAN}</div><div class="tk">Excluye</div><div class="tt">Origen geológico y glaciar</div><div class="ts">Megadeslizamientos, GLOF y Jökulhlaup.</div></div>
 </div>
 <div class="sec"><span>Definiciones técnicas</span><i></i></div>
 <div class="defs">
  <div class="def"><div class="ph" style="background-image:url({IMG['quebrada_dron']})"></div><div class="in">
   <h3>Quebrada aluvional</h3>
   <p class="dd">Cauce de alta pendiente, en forma de «V», que escurre por cuencas relativamente pequeñas.</p>
   <div class="mini">
    <div><b>Respuesta rápida</b><span>Caudales intermitentes ante lluvias</span></div>
    <div><b>Poca amortiguación</b><span>De los máximos de crecida</span></div>
    <div class="full"><b>Mucho sedimento</b><span>Grandes volúmenes en crecidas</span></div>
    <div class="full"><b>Desembocadura</b><span>Tributa a ríos o quebradas, o desemboca en lagos o el mar; eventualmente forma un cono aluvial</span></div>
   </div></div></div>
  <div class="def"><div class="ilub"><img src="{ILU}" alt=""></div><div class="in">
   <h3>Aluvión (flujo de detritos)</h3>
   <p class="dd">Flujo muy rápido de agua y sedimentos que se desplazan juntos, impulsado por la gravedad.</p>
   <div class="big"><b>Cv <i>&gt;</i> 40%</b><span>Concentración de sedimentos superior a la que transporta un flujo líquido</span></div>
   <div class="mini">
    <div><b>Origen</b><span>Remociones en masa en laderas o fallas del cauce</span></div>
    <div><b>Arrastra</b><span>Desde arcillas hasta bloques, troncos y restos</span></div>
   </div></div></div>
 </div>
 <div class="estr">
  <div class="vol"><div class="sec sec2"><span>Estructura y<br>metodología</span></div>
   <div class="vi"><b>Volumen 1</b><span>Alcance y Definiciones</span></div>
   <div class="vi"><b>Volumen 2</b><span>Estudios Básicos</span></div>
   <div class="vi"><b>Volumen 3</b><span>Estrategias de Mitigación</span></div>
   <div class="vi"><b>Volumen 4</b><span>Ejemplo de Aplicación</span></div>
  </div>
  {ring()}
 </div>
</div></div></div>"""

P2 = f"""<div class="sheet v2"><div class="page">
{header([('valle', '50% 62%')], slogan=True)}
<div class="body">
 <div class="bar"></div>
 <h1 class="h1b">Validación técnica<br>y actualización del Manual</h1>
 <div class="who"><div class="ic">{I_USERS}</div><p>Un <b>proceso participativo</b> para fortalecer el Manual con aportes del sector público, privado y universidades.</p></div>
 <div class="tl">
  <div class="st"><div class="nd">1</div><h3>Convocatoria y acceso</h3><p>Manifiesta interés, designa titular y reemplazante y recibe acceso restringido</p></div>
  <div class="st"><div class="nd">2</div><h3>Revisión y observaciones</h3><p>Revisa la versión enero 2026 y propone cambios</p></div>
  <div class="st"><div class="nd">3</div><h3>Sistematización y diagnóstico</h3><p>Mesa Técnica DOH–UChile prioriza brechas</p></div>
  <div class="st"><div class="nd">4</div><h3>Actualización del Manual</h3><p>Ajustes técnicos y editoriales, con retroalimentación</p></div>
  <div class="st"><div class="nd">5</div><h3>Difusión y lanzamiento oficial</h3><p>Manual actualizado, en camino a Norma Técnica MOP, con acceso abierto al documento</p></div>
 </div>
 <div class="sec"><span>Dos talleres técnicos</span><i></i></div>
 <div class="tw2" style="margin-top:0">
  <div class="tc"><div class="ic">{I_BOOK}</div><div class="tn">Taller 1</div><h4>Inducción al uso del Manual</h4><p>Metodologías, ejemplo de aplicación y discusión técnica.</p></div>
  <div class="tc"><div class="ic">{I_CHAT}</div><div class="tn">Taller 2</div><h4>Retroalimentación</h4><p>Brechas, ajustes y caso práctico guiado.</p></div>
  <div class="cup"><b>40</b><span>cupos para<br>talleres</span></div>
 </div>
 <div class="fin"><img src="{IMG['mapa']}" alt="Mapa de amenaza">
  <div class="cta">¡Únete y contribuye a fortalecer el <em>Manual de Quebradas</em>!</div></div>
</div></div></div>"""

out = B / ('brochure_v2_bleed.html' if BLEED else 'brochure_v2.html')
out.write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Brochure Manual de Quebradas V2</title><style>{CSS}{CSS2}</style></head><body>{P1}{P2}</body></html>')
print(out)
