"""Brochure A5 tiro y retiro — Manual de Quebradas (DOH). Uso: python3 gen_brochure.py [bleed_mm]"""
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
    D = 53.0; k = D / 62; c = D / 2; ro = 30.5 * k; ri = 11.5 * k; rl = 21.2 * k
    parts = [f'<circle cx="{c}" cy="{c}" r="{ro}" fill="#e2281e"/>']
    for i in range(5):  # separadores
        a = math.radians(-90 + 36 + 72 * i)
        parts.append(f'<line x1="{c+ri*math.cos(a):.2f}" y1="{c+ri*math.sin(a):.2f}" x2="{c+ro*math.cos(a):.2f}" '
                     f'y2="{c+ro*math.sin(a):.2f}" stroke="#2f3030" stroke-width=".7"/>')
        # flecha en el borde, sentido horario
        ar = ro - 2.0; a0 = a - math.radians(7); a1 = a + math.radians(5)
        x0, y0 = c + ar * math.cos(a0), c + ar * math.sin(a0)
        x1, y1 = c + ar * math.cos(a1), c + ar * math.sin(a1)
        parts.append(f'<path d="M{x0:.2f},{y0:.2f} A{ar},{ar} 0 0 1 {x1:.2f},{y1:.2f}" fill="none" stroke="#fff" stroke-width=".55" stroke-linecap="round"/>')
        t = a1 + math.pi / 2  # tangente
        for s in (1, -1):
            ang = t + math.pi + s * math.radians(35)
            parts.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x1+1.3*math.cos(ang):.2f}" y2="{y1+1.3*math.sin(ang):.2f}" stroke="#fff" stroke-width=".55" stroke-linecap="round"/>')
    parts.append(f'<circle cx="{c}" cy="{c}" r="{ri}" fill="#fff"/>')
    labels = []
    for i, txt in enumerate(SEG):
        a = math.radians(-90 + 72 * i)
        x, y = c + rl * math.cos(a), c + rl * math.sin(a)
        w = 15.2 if len(txt) > 40 else 13.2
        fs = 4.35 if len(txt) > 40 else 5.3
        labels.append(f'<div class="rl" style="left:{x - w/2:.2f}mm;top:{y:.2f}mm;width:{w}mm;font-size:{fs}pt">{txt}</div>')
    return (f'<div class="ring" style="width:{D}mm;height:{D}mm"><svg viewBox="0 0 {D} {D}" width="{D}mm" height="{D}mm">'
            + ''.join(parts) + '</svg>' + ''.join(labels)
            + f'<div class="rc" style="left:{c-ri}mm;top:{c-ri}mm;width:{2*ri}mm;height:{2*ri}mm">Manual de<br>Quebradas</div></div>')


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
.estr{{display:grid;grid-template-columns:1fr 53mm;gap:4mm;align-items:start}}
.vol{{display:flex;flex-direction:column;gap:3.2mm;margin-top:2.6mm}}
.vol .sec2{{border:0;padding:0;margin:0 0 1.4mm;display:block}} .vol .sec2 span{{white-space:normal;line-height:1.2;display:block}}
.vol .sec2::after{{content:'';display:block;width:11mm;height:.8mm;background:#e2281e;margin-top:1.6mm}}
.vol div{{display:flex;align-items:baseline;gap:1.6mm;font-size:8pt;font-weight:500;border-left:1mm solid #e2281e;padding-left:2.4mm}}
.vol b{{color:#fff;font-weight:800;white-space:nowrap}}
.ring{{position:relative;margin-top:2.2mm}}
.ring svg{{position:absolute;left:0;top:0}}
.rl{{position:absolute;transform:translateY(-50%);text-align:center;color:#fff;font-weight:700;line-height:1.12}}
.rc{{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;color:#2f3030;font-weight:800;font-size:6.4pt;line-height:1.1}}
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

P1 = f"""<div class="sheet"><div class="page">
{header([('quebrada_aerea', '50% 45%'), ('quebrada_dron', '50% 60%'), ('bomberos', '40% 60%')])}
<div class="body">
 <div class="bar"></div>
 <h1>Manual de Quebradas</h1>
 <div class="h1sub">Para el estudio de aluviones</div>
 <div class="obj"><div class="kick">Objetivo</div>
  <p>Proporcionar criterios, metodologías, recomendaciones y planos tipos para la determinación de la amenaza aluvional y el diseño de estrategias de mitigación, para los estudios en quebradas que encargue la Dirección de Obras Hidráulicas.</p></div>
 <div class="cols">
  <div class="col"><div class="kick">Fenómenos considerados</div>
   <p>Se enfoca en aluviones de origen pluvial, que concentran la gran mayoría de los eventos registrados en el país. Excluye los de origen geológico (megadeslizamientos), y fenómenos glaciares o paraglaciares (GLOF y Jökulhlaup).</p></div>
  <div class="col"><div class="kick">Ámbito de aplicación</div>
   <p>Quebradas con potencial aluvional, principalmente en cuencas menores a ~30 km². En cuencas mayores, el análisis se debe realizar por subcuencas, diferenciando procesos aluvionales y fluviales.</p></div>
 </div>
 <div class="sec"><span>Definiciones técnicas</span><i></i></div>
 <div class="cards">
  <div class="card"><h3>Quebrada aluvional</h3>
   <p>Cauce de alta pendiente, relativamente recto, de sección transversal en forma de «V» y escaso o nulo desarrollo de planicies de inundación, que escurre por cuencas relativamente pequeñas. Está limitada por laderas y eventuales tributarios que aportan sedimentos coluviales y/o aluviales.</p>
   <h4>Características principales</h4>
   <ul><li>Caudales intermitentes y respuesta hidrológica rápida ante precipitaciones líquidas.</li>
   <li>Escasa capacidad de amortiguar los máximos de crecida.</li>
   <li>Puede tributar a ríos u otras quebradas, o desembocar en lagos o el mar, desarrollando eventualmente un cono aluvial.</li>
   <li>Durante crecidas, puede transportar grandes volúmenes de sedimentos.</li></ul></div>
  <div class="card"><h3>Aluvión (Flujo de Detritos)</h3>
   <p>Flujo rápido a extremadamente rápido de una mezcla de agua y sedimentos, impulsado por la gravedad, donde ambas fases se desplazan conjuntamente.</p>
   <h4>Mecanismo de generación</h4>
   <p>Se originan por remociones en masa desde laderas o fallas de segmentos del cauce, alcanzando altas concentraciones de sedimentos (Cv &gt; 40%), superiores a la capacidad de transporte de un flujo líquido. Este mecanismo los diferencia de los procesos fluviales.</p>
   <h4>Composición</h4>
   <p>Sedimentos de diversos tamaños, desde arcillas hasta grandes bloques de roca, además de troncos y materiales antrópicos que incorpora a su paso.</p>
   <img class="ilu cilu" src="{ILU}" alt=""></div>
 </div>
 <div class="estr">
  <div class="vol"><div class="sec sec2"><span>Estructura del documento<br>y metodología</span></div>
   <div><b>Volumen 1</b> Alcance y Definiciones</div>
   <div><b>Volumen 2</b> Estudios Básicos</div>
   <div><b>Volumen 3</b> Estrategias de Mitigación</div>
   <div><b>Volumen 4</b> Ejemplo de Aplicación</div>
  </div>
  {ring()}
 </div>
</div></div></div>"""

P2 = f"""<div class="sheet"><div class="page">
{header([('valle', '50% 62%')], slogan=True)}
<div class="body">
 <div class="bar"></div>
 <h1 class="h1b">Validación técnica<br>y actualización del Manual</h1>
 <p class="intro">Proceso participativo para fortalecer el Manual con aportes de entidades y profesionales del sector público, privado y universidades.</p>
 <div class="steps">
  <div class="step"><div class="num">01</div><div><h3>Convocatoria y acceso</h3><p>Manifestación de interés, designación de titular y reemplazante, y habilitación de acceso restringido.</p></div></div>
  <div class="step"><div class="num">02</div><div><h3>Revisión y observaciones</h3><p>Consulta de la versión enero 2026 y registro de propuestas de modificación.</p></div></div>
  <div class="step"><div class="num">03</div><div><h3>Sistematización y diagnóstico</h3><p>Mesa Técnica DOH–UChile: clasifica, evalúa y prioriza brechas, observaciones y sugerencias.</p></div></div>
  <div class="step"><div class="num">04</div><div><h3>Actualización del Manual</h3><p>Ajustes técnicos y editoriales; retroalimentación de parte de las entidades adheridas al proceso y recomendaciones para futuras ediciones.</p></div></div>
  <div class="step"><div class="num">05</div><div><h3>Difusión y lanzamiento oficial</h3><p>Presentación de la versión actualizada del Manual para su transformación en una Norma Técnica del MOP y acceso abierto al documento.</p></div></div>
 </div>
 <div class="tall">
  <div><div class="kick">Dos talleres técnicos complementarios</div>
   <div class="tw">
    <div><div class="tn">Taller 1</div><h4>Inducción al uso del Manual</h4><p>Presentación de metodologías, ejemplo de aplicación y discusión técnica.</p></div>
    <div><div class="tn">Taller 2</div><h4>Retroalimentación</h4><p>Presentación de brechas y ajustes; caso práctico guiado.</p></div>
   </div></div>
  <div class="cupos"><b>40</b><span>cupos para<br>talleres</span></div>
 </div>
 <div class="mapa"><img src="{IMG['mapa']}" alt="Mapa de amenaza">
  <div class="cta">¡Únete y contribuye a fortalecer el <em>Manual de Quebradas</em>!</div></div>
</div></div></div>"""

out = B / ('brochure_bleed.html' if BLEED else 'brochure.html')
out.write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Brochure Manual de Quebradas</title><style>{CSS}</style></head><body>{P1}{P2}</body></html>')
print(out)
