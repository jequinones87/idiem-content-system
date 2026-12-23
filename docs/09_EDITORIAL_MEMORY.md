# 09 — Memoria editorial (antecedentes para futuros posts)

> Este archivo es **memoria acumulada** de las decisiones de tono, estilo y hechos
> que el equipo de IDIEM valida sobre los posts. Cada corrección aprobada se guarda
> aquí para que los posts futuros la respeten **sin volver a pedirla**. Es fuente de
> verdad editorial y complementa a `CLAUDE.md` y al paquete 2A.2 (fuente factual).
>
> Regla: si una corrección de un revisor contradice algo de aquí, se actualiza este
> archivo (con fecha) — no se ignora.

## Reglas factuales (NO negociables)

Estas nacen de correcciones del equipo. Son de aplicación obligatoria.

### Green Hospital (célula IHA)
- **Green Hospital es una certificación PROPIA de IDIEM.** No es un esquema de un
  tercero que IDIEM "apoya": IDIEM la impulsa y la otorga (existe "Nivel Oro").
- **NO mencionar a "Salud sin Daño" / "Salud sin Daños"** ni presentarla como socia.
  Esa organización **ya no** forma parte del programa. (Corrección 2026-08-28.)
- Green Hospital **se complementa con otras certificaciones**, p. ej. **ISO 50001**
  (gestión de la energía). Escribir "ISO 50001" (no "ISO 50.0001").
- Su evaluación abarca: eficiencia energética y reducción de emisiones, gestión de
  residuos clínicos, uso sostenible de agua y materiales, compras responsables y
  promoción de la salud ambiental.

### Ensayos no destructivos / soldaduras (célula LMD)
- **La soldadura se INSPECCIONA, no se "verifica/certifica" una por una.** La
  inspección es por **muestreo, según el plan de inspección**. Evitar titulares como
  "cada soldadura verificada".
- **Lo que se CALIFICA es el soldador** (y el procedimiento de soldadura), **no la
  soldadura**. No hablar de "calificación de soldaduras". Sí es correcto: "asesoría
  en la calificación de procedimientos y de soldadores". (Corrección 2026-08-28.)

### Acústica (célula IPR)
- Norma vigente de ruido: **D.S. 38/2011 MMA** (referible como "D.S. 38-11 MMA");
  mencionar cuando aplique el **futuro D.D. 14/24**.

### Temas y personas sensibles (MKT, 30-09-2026)
- **Centro Cultural GAM:** tema sensible hoy. **No usarlo como caso** (KB-IPR-023) hasta nuevo aviso.
- **David Silva (Jefe División Aceros Control):** no le gusta compartir contenido. **No publicar
  aprendizajes, contenidos ni resúmenes de sus charlas o webinars.** La logística de eventos
  donde es relator sí se puede comunicar.
- Regla general: todo post que **nombre un proyecto o caso** se marca para que MKT valide su
  sensibilidad antes de redactar.
- ⛔ **ITO — tema VETADO (MKT, 19-10-2026, ampliado y hecho ejecutable el 2026-12-16).** No sale en
  redes **nada que diga ITO**, en ninguna de sus formas: *inspección técnica de obra(s)*,
  *inspección de obra(s)*, *inspección técnica* a secas, *asesoría a la inspección técnica*,
  *asesoría a la Inspección Fiscal*, *Inspección Fiscal*, *supervisión de obras*, `#InspecciónTécnica`,
  `#ITO`. No se planifica, no se redacta, no se grafica y **tampoco se menciona de paso** dentro de
  un post de otro servicio. Fuentes bloqueadas: `KB-IPR-001` y la rama web `WEB-005/014/023/030/085/
  086/137/138/140/141`. Sigue permitido lo adyacente que no es ITO: ensayos, END, control de calidad
  de materiales, `KB-IOM-027` (inspección de estructuras de acero y peritajes de falla), inspección de
  plantas de hormigón. Regla ejecutable: `config/blocked_topics.json` (BLK-001); detalle:
  `docs/15_TEMAS_VETADOS.md`.
  **Ejemplo de lo que NO debe detallarse en redes** (entregado por MKT): el post #8 de noviembre 2026,
  "Calidad en los informes · Asesoría a Inspección Fiscal · ISO 9001:2015" (`PLAN-KB-IPR-001-08`).
  **Alcanzó a publicarse el 2026-11-20**; queda `BLOCKED_TOPIC` y con **takedown manual pendiente**
  en LinkedIn. El bloqueo del repo impide repetirlo, no retira lo ya publicado.
  **Por qué se hizo ejecutable:** la regla de 19-10-2026 existía solo como texto y el post #8 —ya
  armado el 01-10— se programó igual. Una regla que vive solo en un documento no detiene una grilla
  que ya estaba hecha.
- **Un caso/proyecto nombrado va en UN solo post por mes** (MKT, 01-10-2026). Si otro post toca el
  mismo servicio, se redacta como servicio genérico, sin repetir el caso. Ej.: nov-2026, el Aeropuerto
  AMB queda solo en el post de laboratorio en obra; el de incendios va sin mencionarlo.
- **Laboratorio en obra:** el foco es el concepto (laboratorio dentro de la obra, junto a los frentes
  de trabajo) ilustrado con el caso, no el material (hormigones). (MKT, 01-10-2026.)

### Operación minera (célula IOM) — MKT, 05-10-2026
- **Depósitos de relaves:** infraestructura crítica que requiere **control 24/7** por seguridad y que
  **nunca está terminada** (crece mientras la operación continúa): el monitoreo es un proceso que no
  termina. Explicar *por qué* se monitorea, no solo nombrar el servicio. (Input experto MKT: se usa como
  característica de la infraestructura; la capacidad IDIEM sigue siendo literal: monitoreo a distancia
  para resguardar de manera permanente la seguridad.)
- **SIM (gestión de integridad estructural):** la secuencia es planificación → antecedentes → inspecciones
  → instrumentación/**monitoreo**. El **monitoreo siempre va al final**.
- **Control de productividad (KB-IOM-019/020):** ⛔ no usar hasta nuevo aviso — MKT no tiene certeza del
  servicio. Los servicios de productividad del sitio web (área Productividad, pérdida de productividad en
  controversias, industrialización) **sí están disponibles en VERIFY** (MKT, 19-10-2026): se verifican y
  corrigen cuando aparezcan en un post, sin apoyarse en KB-IOM-019/020.
- **HDPE:** los ensayos "verifican el cumplimiento del proyecto" (formulación preferida por MKT).

### Contenidos desde fuentes expertas (MKT, 14-10-2026)
- Los posts basados en charlas/presentaciones de especialistas **no nombran ni citan al expositor ni a la
  charla**: el foco es el tema. Ver `docs/11_FUENTES_EXPERTAS_Y_BANCO_DE_TEMAS.md`.

### División de Aguas y Ley 21.094 (SRC-007, recibida 28-10-2026)
- Recursos hídricos, agua potable rural y riesgo aluvional **no están en 2A.2**, pero MKT confirmó
  (28-10-2026) que los servicios están vigentes y se pueden comunicar: se citan como `SRC-007#C01–C03`.
  No inventar alcances fuera de lo literal de SRC-007.
- **Célula:** aguas con foco en **INFRA PÚBLICA RESILIENTE** (MKT, 28-10-2026), incluido el caso de postas
  y escuelas rurales de la Araucanía (no es infraestructura hospitalaria).
- **Se pueden nombrar** proyectos y mandantes de SRC-007 (DGA, DOH/DGOP, Araucanía, Biobío, Magallanes,
  Quebrada de Macul), con fechas y alcances literales.
- **Ley 21.094 (Ley de Universidades): NO se aborda en RRSS** (MKT, 28-10-2026). Tampoco art. 37, Ley
  19.886, dictámenes/resoluciones CGR ni montos UTM. Aplica también a AUX-010…AUX-016 de 2A.2 (bloqueados
  en `config/cell_rules.json`).
- No publicar el plazo "1 mes (?)" ni la lista de organismos con convenio; sin superlativos ("líder").
- Cifras institucionales vigentes (MKT, 28-10-2026): 800+ ingenieros y técnicos, 450.000 ensayos/año,
  540 estudios de ingeniería/año.

### Aluviones y mitigación aluvional (SRC-008/009, usuario 28-10-2026)
> Ojo: la fuente SRC-007 (División de Aguas) autoriza nombrar Quebrada de Macul **en sus contenidos**; para los
> extras de aluviones basados en SRC-008/009 el usuario pidió **no nombrar proyectos** (28-10-2026). Si un post
> mezcla ambas fuentes, preguntar a MKT antes de nombrar.
- Servicio a promover como **extra de noviembre 2026** por la contingencia de lluvias y aluviones.
- En 2A.2 solo existe como reserva (R0001/R0002, `RESERVE_FACTUAL`, fuera de las células priorizadas):
  **sin knowledge_id activo**. MKT (28-10-2026) confirmó: servicio vigente, célula **IPR**; se cita como
  auxiliary_id SRC-008/009.
- **No nombrar proyectos** (Camiña/Tarapacá, Plan Atacama, Huasco, Macul, Mosco) ni el Manual de Quebradas
  (MKT 28-10-2026). Tampoco usar imágenes que los identifiquen.
- Enfoque MKT: educativo y explicativo, no explícitamente comercial, pero que muestre el servicio y
  apunte a concretar reuniones.
- Tono: sin usar la emergencia ni sus víctimas como gancho; sin insinuar participación de IDIEM en
  eventos recientes; sin superlativos.

### Ingeniería contractual (célula IHA)
- Ámbitos que IDIEM atiende de forma explícita en el sector Salud: **análisis de
  programación**, **análisis ante término anticipado de contrato**, respaldo técnico
  para gestión de contratos y **reclamaciones**.

## ⚠️ Estrategia editorial y control de sesgos (desde noviembre 2026) — MANDA

La auditoría de sept 2026 detectó que los posts eran técnicamente distintos pero
**narrativamente iguales** (octubre: CTA `contact` 9/12, ~4 arquetipos, dos fórmulas de
CTA repetidas ~5 veces cada una). Regla vigente: **`docs/10_ESTRATEGIA_EDITORIAL_Y_SESGOS.md`**
+ **`config/editorial_diversity.json`**. En resumen:

- Preguntar **"¿ya contamos algo parecido de esta misma manera?"**, no solo "¿ya hablamos
  de este servicio?".
- **Antes de redactar** se asigna a cada post: arquetipo (6–8 por mes), `hook_type`,
  `cta_type`, pain point y claim. El texto se escribe **con esas restricciones**.
- **CTA por intención** (contacto, conversación técnica, profundización, conocimiento,
  evento, descarga, descubrimiento). **`contact` NO es default.** No repetir textual.
- Narrativa **desde la necesidad del cliente**, valor técnico **antes** que lo comercial;
  no todo post termina en venta explícita.
- **Longitud: referencia 900 caracteres, flexible desde 19-10-2026 (objetivo 820–880), 1–2 emojis por párrafo máximo.**
- Octubre **no se regenera** (cerrado manualmente); su versión definitiva debe
  consolidarse como memoria.

## ✅ Checklist de aprendizajes para planificar cada mes (desde diciembre 2026)

Destilado de las rondas MKT de septiembre a noviembre 2026 (detalle y fechas en la bitácora). Octubre y
noviembre ya están publicados/programados y **no se retocan**; lo que sigue es lo que esos meses dejaron
como regla para **diciembre en adelante**. Se recorre **antes** de presentar la grilla a MKT.

**A. Antes de proponer temas**
1. Archivar el mes anterior en `content/archive/` y leer los **2 meses previos**: no repetir
   `knowledge_id`, subtema, claim, pain point, gancho ni CTA (09-04 · 30-09).
2. Revisar `config/efemerides.json` (incluye saludos de Navidad y Año Nuevo), el banco de temas
   (`config/topic_bank/`) y Sales Intelligence (`knowledge/sales_intelligence/`).
3. Si una célula no tiene material fresco (hoy **Lab Minero Digital** y **Hospitalaria**), **pedir insumos**
   a MKT o hacer menos posts; no rellenar con versiones parecidas (09-04 · 05-10).
4. Excluir lo bloqueado: **temas vetados de `config/blocked_topics.json`** (hoy BLK-001 = ITO /
   inspección técnica de obra / Inspección Fiscal, en cualquier forma), control de productividad
   (KB-IOM-019/020), Centro Cultural GAM como caso, contenidos de charlas de David Silva; no nombrar
   expositores ni charlas de origen (30-09 · 05-10 · 14-10 · 16-12). El planner y el retrieval ya
   excluyen los `knowledge_id` vetados, y `python -m idiem.editorial_qa --month AAAA-MM` marca
   `FAIL blocked_topic` si uno se cuela.
5. Un caso/proyecto nombrado va en **un solo post por mes**, y todo post que nombre un caso se marca
   para que MKT valide su sensibilidad **antes** de redactar (30-09 · 01-10).

**B. Tabla de asignación (antes de redactar, la aprueba MKT)**
6. Por post: arquetipo · hook_type · cta_type · pain point · claim, con los límites de
   `config/editorial_diversity.json` (6–8 arquetipos, sin repetir en posts consecutivos, `contact` no es
   default). Después correr `python -m idiem.editorial_qa --month AAAA-MM`.

**C. Al redactar el copy**
7. Explicar **por qué** importa (la necesidad del cliente), no solo nombrar el servicio (relaves, 05-10).
8. Nombrar el servicio **exacto** que presta IDIEM, sin ampliarlo: IDIEM **instrumenta** el tranque para su
   monitoreo, no "monitorea" (19-10); en SIM el monitoreo va al final (05-10); HDPE: los ensayos
   "verifican el cumplimiento del proyecto"; la soldadura se inspecciona y se califica al soldador.
9. En cumplimiento normativo, hablar de **detectar brechas**; nunca insinuar que la norma se puede saltar (09-07).
10. Ítems `NAME_ONLY_DO_NOT_EXPAND` o con poco detalle en 2A.2 van a alto nivel, sin inventar ensayos ni
    cifras (09-04). Sin superlativos ni rankings (Triaxial, 09-03).
11. **Las ediciones de MKT son "oro":** se respetan literal. El largo de 900 es **referencia flexible**
    (MKT 19-10-2026): se puede escribir más o menos si el contenido lo necesita. Si un copy pasa de 900,
    se deja anotado el motivo (`length_override`) para que el QA lo registre; no recortar textos de MKT.

**D. Al diseñar la pieza**
12. Bajadas de carrusel con valor (por qué importa · qué aporta IDIEM · qué gana el cliente), no
    repetir el título (01-10).
13. La foto debe mostrar **el objeto real del servicio** (peritaje de componentes → piezas o ensayos
    mecánicos, no estructura ni pavimento; 09-24). Fotos de la librería de Drive; no repetir una foto usada
    en los **3 meses previos** (el QA lo avisa); anillo rojo al lado contrario de la cara (09-04); al dividir
    una foto, igualar la exposición de ambas mitades (09-21). Sin siglas de célula en la pieza.
14. Videos: solo con la skill `video-carrusel-idiem` (el método propio fue rechazado, 13-10).
14b. **Posicionamiento (16-11):** ninguna pieza ni copy presenta a IDIEM como "empresa de ingeniería" ni dice
    que IDIEM construye; IDIEM = ensayos, laboratorios de estructuras y materiales (ver "Piezas institucionales").

**E. Antes de programar**
15. **Ningún post se programa con un `VERIFY` abierto.** El #8 de noviembre quedó programado con la vigencia
    de ISO 9001:2015 sin confirmar; desde diciembre, el VERIFY se cierra con MKT o el dato sale del copy.
16. Workstation con el historial de cambios poblado en cada ronda (09-04); cada ronda MKT se registra en la
    bitácora y, al cerrar el mes, se archiva con estados (`design_system/archive_month_plan.py`).
17. **Cuando MKT fija una restricción nueva, repasar las grillas ya armadas y los meses archivados, no solo
    los posts futuros** (16-12). El veto de AITO del 19-10 no alcanzó al #8 de noviembre —armado el 01-10—
    y el post se publicó el 20-11. Chequeo: `PYTHONPATH=src python3 -m idiem.blocked_topics "texto"` o
    `python -m idiem.editorial_qa --month AAAA-MM` sobre los meses ya cerrados.
18. **Un veto no retira lo publicado.** Si alcanza a una pieza ya en LinkedIn, marcarla con
    `takedown_required` / `takedown_status` y pedir a MKT que la baje; el repo no puede hacerlo (16-12).

## Estilo y tono del copy (voz de marca, según ediciones aprobadas por MKT)

El equipo de MKT (Kike) es la autoridad de tono. Patrones observados en sus reescrituras
(**válidos como voz, NO como plantilla fija** — ver sección anterior):

- **Largo: referencia de 900 caracteres, flexible** (fijado como regla dura el 2026-08-31; **flexible desde
  el 2026-10-19**, MKT: "podemos hacer más o menos caracteres si es necesario"). Cuenta el copy completo
  (gancho + desarrollo + CTA + hashtags, incluidos emojis y saltos). Objetivo 820–880 (MKT 30-09-2026);
  si se supera 900, registrar el motivo. Excepción: posts de evento con URL (ver `config/editorial_diversity.json`).
- **Estructura** *(solo arquetipo `problem_impact_capability`, no default)*: gancho →
  problema/contexto → solución **"En #IDIEM ..."** → cierre de valor ✅ → CTA → hashtags.
  Los demás arquetipos ordenan el relato distinto.
- **Listas**: cuando hay entregables/beneficios, usar viñetas con `*` (un ítem por
  línea), como en el post de programación de obra.
- **Emojis**: sí, pero **medidos y temáticos** (🏥 🔊 🔥 🔍 🛡️ 📐 ♻️ 🩺 ✅ 📩 👉 🏗️ 🇨🇱).
  Uno o dos por párrafo, nunca decorativos en exceso.
- **#IDIEM**: se usa como mención inline dentro del cuerpo ("En #IDIEM realizamos…").
  Kike alterna a veces con "En IDIEM" en prosa; respetar su texto literal cuando lo
  entrega.
- **Sin superlativos** (GR-04): nada de "líderes", "los mejores", "#1", etc.
- **Hashtags**: `#IDIEM` + 4–6 temáticos (p. ej. #Minería #Ingeniería #Seguridad).
- **CTA**: se elige por **intención** (`cta_type`) y se redacta cada vez. ⛔ Las fórmulas
  "Contáctanos y conversemos sobre tu caso" y "Contáctanos a través de nuestros canales
  oficiales" quedaron **sobreusadas** en octubre: no usarlas como default ni repetirlas.
- **Registro**: profesional, técnico pero accesible, orientado al beneficio y a la
  evidencia técnica.

## Reglas de diseño (piezas)

- **NO** incluir las siglas de célula (IHA, IOM, etc.) en la pieza: es manejo interno.
- **Carruseles** → diseño **foto de fondo (Plantilla 02)**: portada + intermedias
  numeradas (ícono + palabra en caja roja + bajada) + cierre de marca. NO diseño plano.
- **Textos de las láminas de carrusel (MKT, 01-10-2026):** el título puede ser una etiqueta corta, pero
  la **bajada debe decir algo relevante**: por qué importa (riesgo/necesidad del cliente), qué aporta
  IDIEM y qué gana el cliente (propuesta de valor), con el mismo nivel del copy del post. ⛔ No sirve
  repetir el título con otras palabras ni listar el componente sin su valor. Si hay un caso, la lámina
  del caso explica la participación de IDIEM. Todo sigue trazando a 2A.2 (sin inventar beneficios ni
  resultados; con `USE_WITH_MATIZ` el valor se expresa como propósito, sin ampliar el alcance).
- **Videos (MKT 13-10-2026) — OBLIGATORIO usar la skill `.claude/skills/video-carrusel-idiem/`** (leer su
  SKILL.md). Pipeline fijo: config JSON → `build.py` → `music.py` (si se pide) → `render.py` (cuadro a cuadro
  con `window.seek(t)`) → `qa.py`. Reglas clave:
  - ⛔ Nunca animar las láminas como imágenes planas (zoom/fundido del PNG), ni grabar pantalla en tiempo
    real, ni IA generativa de video, ni fuentes de reemplazo. Se reconstruye en capas: foto limpia original
    de la librería + textos reales en HTML (Montserrat incrustada) + logo SVG.
  - Textos **literales** de las láminas aprobadas, con sus mismos saltos de línea; no resumir ni reescribir.
  - Movimiento sobrio de marca: un solo fondo con zoom lento 1,00→1,10 y velo; entradas expo-out, salidas
    cubic-in; títulos palabra a palabra desde máscara; caja roja que se barre; íconos Lucide trazo a trazo;
    párrafo línea a línea; logo y número persistentes; cierre que **termina sobre el logo**.
  - Tiempos: portada 4 s · láminas 5,5–9 s (`1,6 + palabras/4,4`) · cierre ≈ 6 s; cortes en múltiplos de
    0,5 s (120 BPM). Si supera ~45 s, avisar a MKT antes de renderizar (no recortar textos).
  - Música solo si se pide: pista original de `music.py` (−17 LUFS, pico ≤ −1 dBTP). Entregar MP4 con y sin
    música y decir que la música **requiere aprobación auditiva** de una persona.
  - QA obligatorio: chequeos técnicos de `qa.py` + revisar a ojo `hoja_transiciones.jpg` y `comparacion.jpg`.
  - Entrega: `video.mp4`, `video_musica.mp4`, `video.html` y nota de diferencias con la pieza aprobada.
- **Estáticos** → formato **Servicios (Plantilla 01)**: círculo rojo con servicio +
  mensaje clave + baseline.
- **Fotos**: preferir **fotos propias de faena** de la librería de IDIEM cuando existan;
  Adobe Stock (colección libre) solo como sustituto cuando no hay foto propia adecuada.
  Cada foto traza a su origen (Drive / Adobe Stock #id).
- **Sellos/logos de certificación** (p. ej. Green Hospital) van como overlay en la
  esquina inferior derecha, sin tapar el círculo ni el logo IDIEM, manteniendo la
  foto de fondo.

## Efemérides clave del sector (calendario de contenidos)

Al planificar la grilla de **cada mes**, revisar `config/efemerides.json` y sumar una
pieza conmemorativa si el mes cae en una de estas fechas (adicional a los 16 posts base):

| Fecha | Efeméride | Líneas IDIEM | Traza |
|---|---|---|---|
| 18 sep | Fiestas Patrias (Chile) | Saludo institucional patrio | **NO** traza → saludo general |
| 5 oct | Día Mundial de la Arquitectura | Revisión de proyectos, BIM (IPR/IHA) | puede trazar a knowledge_id |
| 13 oct | Reducción del Riesgo de Desastres | **Fecha fuerte:** vulnerabilidad/integridad estructural, resiliencia, geotecnia, monitoreo, **riesgo/peritaje de incendios** y **continuidad operacional** (IOM/IPR/LMD) | puede trazar a knowledge_id |
| 17 oct | Día del Geólogo (Chile) | Geotecnia y rocas, mecánica de suelos (LMD/IOM) | puede trazar a knowledge_id |
| 26 nov | Transporte Sostenible | INFRA CRÍTICA TRANSPORTE (**CONTENT_GAP**) | **NO** técnico → institucional general |
| 5 dic | Día Mundial del Suelo | Mecánica de suelos, ensayos de suelos, geotecnia (LMD/IPR/IOM) | puede trazar a knowledge_id |
| 25 dic | Navidad | Saludo institucional (cierre de año) | **NO** traza → saludo general |
| 31 dic | Año Nuevo | Saludo institucional (proyección) | **NO** traza → saludo general |

Regla: mismas cautelas que un saludo — las que no tienen respaldo técnico en 2A.2 se
mantienen institucionales/generales; **Transporte Sostenible** no puede afirmar
capacidades técnicas (la célula ICT no tiene conocimiento activo).

## Piezas institucionales (saludos)

- Los **saludos** (Fiestas Patrias, etc.) son piezas conmemorativas que **NO trazan a
  un knowledge_id**. Se mantienen **generales**: sin afirmar proyectos, fechas ni
  cifras específicas de IDIEM que no estén respaldadas por la librería 2A.2.
- ~~Mensaje válido: aporte general de "ciencia e ingeniería al desarrollo de la
  infraestructura del país".~~ **Reemplazado por MKT el 16-11-2026** (ver "Posicionamiento" abajo).
  Si se quieren hitos concretos (año de fundación, obras emblemáticas), deben confirmarse contra la
  librería antes de publicarse.
- **Posicionamiento institucional (MKT, 16-11-2026) — OBLIGATORIO:** IDIEM **no es una empresa
  dedicada a la ingeniería**: se dedica a **ensayos, laboratorios de estructuras y materiales**. Y
  **IDIEM no construye**. En saludos, efemérides y textos institucionales:
  - no usar "aportamos ciencia e ingeniería…", "un año de ciencia e ingeniería", "#Ingeniería" como
    identidad, "construir con nosotros", "construimos", "confían en la ingeniería para construir";
  - sí: ensayos, laboratorios de estructuras y materiales, inspección, información técnica confiable,
    **confianza** de clientes y colaboradores.
  - **Excepción confirmada por MKT (17-11-2026):** los **nombres de servicio** literales de 2A.2 que
    contienen "ingeniería" (p. ej. "ingeniería y evaluación de riesgos de incendios", post #2 de diciembre)
    **se mantienen**. La regla aplica a cómo IDIEM se presenta a sí mismo (identidad, saludos, claims
    institucionales), no al nombre de un servicio.
- **Saludos de fin de año (MKT, 16-11-2026):** la frase del año va como **"Un año más…"** (no "Un año
  de…", que suena a un solo año); el deseo se dice simple: **"Les deseamos una feliz Navidad."**, sin
  detalle adicional. Año Nuevo: eje en la **confianza**. Fotos del montaje del año: preferir **ensayos,
  laboratorio y terreno** antes que obras; para Año Nuevo, **fotos de territorio** (terreno a lo largo de
  Chile, con presencia IDIEM).

## Memoria de contenidos por mes (archivo)

El contenido publicado de cada mes se **congela** en `content/archive/AAAA-MM.json` (+ `.md`
legible). **Es el archivo mensual consolidado ÚNICO** (integración de ramas, 19-10-2026): reemplaza a
`state/consolidated/`, y `state/published_ledger.json` es solo un índice derivado de él
(`idiem.ledger.build_ledger_from_archive`). Sep/oct se generan con `design_system/archive_month.py`;
desde noviembre, con `design_system/archive_month_plan.py` (lee `state/plans/AAAA-MM_*.json`). Cada archivo guarda, por pieza: célula, subtema,
ángulo editorial, formato, `knowledge_id`/evidencia, copy final, foto (id + traza) y estado; más
un **índice de dedup** (knowledge_ids, subtemas, ángulos y distribución de células usadas).

Regla de uso al planificar un mes nuevo:
1. **Archiva** el mes anterior si aún no está (`archive_month.py --month AAAA-MM --published-all`).
2. **Lee** los archivos previos (al menos el mes inmediatamente anterior) como contexto.
3. **No repitas** los mismos `knowledge_id`, subtemas ni ángulos del mes anterior; rota células y
   temas para que el feed no se sienta repetido.
4. **Actualiza hechos** si algo cambió respecto de lo ya publicado (y refleja la corrección aquí).
5. **No repitas claims, ganchos ni CTAs** del mes anterior (aprendizaje MKT 2026-09-04). Rotar el
   `knowledge_id` no basta: dos posts se "sienten iguales" si repiten el mismo problema-solución,
   la misma evidencia o el mismo CTA. Variar el **CTA** (desde nov-2026: por intención, `cta_type`, según
   `docs/10_ESTRATEGIA_EDITORIAL_Y_SESGOS.md`; no repetir textual), variar el **gancho** (fecha, escenario,
   pregunta, dato) y no reusar el mismo claim técnico. Si 2A.2 no tiene material fresco bien
   documentado, preferir **menos posts sólidos** (o pedir insumos) antes que rellenar con versiones
   parecidas.

Meses archivados: **2026-09** (13 piezas, publicado) · **2026-10** (13 piezas, cerrado por MKT;
copy definitivo de la workstation + huellas asignadas) · **2026-11** (12 piezas; estados congelados al
19-10-2026 y no reverificados contra LinkedIn, salvo el **#8**, que MKT confirmó publicado el
2026-11-20 y que quedó `BLOCKED_TOPIC` por el veto ITO, con **takedown pendiente**).

## Bitácora de correcciones

- **2026-12-16** — MKT: **veto del tema ITO.** "Cualquier cosa que diga ITO debemos sacarlo de
  nuestro contenido." Se entrega como ejemplo el post #8 de noviembre (Asesoría a Inspección
  Fiscal · ISO 9001:2015) como detalle de lo que **no** debe detallarse en redes.
  Aplicado: (1) `config/blocked_topics.json` con el tema BLK-001 y sus términos, `knowledge_id`
  y `WEB-*` bloqueados; (2) barreras en planner, retrieval, drafting, gráfica y QA editorial
  (`src/idiem/blocked_topics.py`, `tests/test_blocked_topics.py`); (3) post #8 retirado
  (`BLOCKED_TOPIC` / `do_not_publish`) en `content/archive/2026-11.*` y `state/plans/2026-11_*`;
  (4) documentado en `docs/15_TEMAS_VETADOS.md` y en `CLAUDE.md`.
  **MKT confirma el mismo 16-12 que el post #8 SÍ se publicó el 2026-11-20**: queda
  `takedown_required` con `takedown_status: PENDIENTE` hasta que MKT lo baje de LinkedIn.
  Barrido de los meses archivados (sep, oct, nov) con el detector: el #8 es la única pieza
  publicada con el tema; septiembre y octubre están limpios.
  Pendiente con MKT: bajar el #8 de LinkedIn; si `WEB-086/138` (certificación de proyectos
  habitacionales) se desbloquea como servicio propio; y si el veto cubre solo el servicio ITO
  o también toda mención de "inspección técnica" en piezas de otros servicios.
  Al integrar las ramas (mismo 16-12) aparecieron **cuatro vías de fuga en las fuentes que
  alimentan la redacción**, ya corregidas: `config/editorial_style.json`/`.md` ponía
  "inspección técnica" como ejemplo de dolor dentro del prompt de drafting;
  `config/subthemes.json` tenía el subtema de `KB-IPR-001`; `knowledge/sales_intelligence/
  transport/metro.md` y `efe.md` ofrecían "Soporte a ITO" como necesidad SAFE; y la
  transcripción `SRC-007` nombra las divisiones "Inspección de Obras"/"Control de Obras"
  (se conserva literal, anotada). Lo cubre el test
  `test_drafting_sources_do_not_reintroduce_blocked_terms`.
- **2026-12-01** — **Ronda MKT 4: segunda vuelta de los videos.** Dos aprendizajes que valen para
  cualquier video futuro:
  - **«No se entiende el servicio» no se arregla con más gráfica.** El video de cuenca explicaba bien
    el *concepto* y dejaba el servicio en el cierre. La solución fue estructural: una sección propia
    **«Qué hacemos en IDIEM»** con los trabajos concretos y **lo que entrega cada uno**, dejando el
    concepto como el porqué y los proyectos como el dónde. Al guionizar un video, el servicio es una
    sección, no una línea del cierre.
  - **Duración:** MKT pidió más tiempo dos veces seguidas. Referencia que quedó: secciones de **6–9 s**
    (no 4–5), con 3–5 s de permanencia después de que entra el último elemento. Totales de enero:
    48 s el de soldaduras y 40 s el de cuenca. Al cambiar la duración hay que **regenerar la música**
    con el `timeline.json` nuevo.
  - Revisar los saltos de línea al editar textos de la composición: un `\n` mal escapado se renderiza
    literal en pantalla y el typecheck no lo detecta. Solo aparece en el QA visual.

- **2026-12-01** — **Ronda MKT 3: los dos videos de enero.** MKT pidió lo mismo para ambos —música de
  fondo, que se entiendan por sí solos, secciones más largas— y para soldaduras, además, pasarlo a 1:1.
  Aprendizajes para los próximos videos:
  - **El formato vertical 9:16 no se usó:** MKT lo devolvió a 1:1. Antes de producir un formato nuevo,
    confirmarlo con MKT; el primer video de cada formato ya requería su aprobación.
  - **«Que se entienda por sí solo» = infografía, no título grande.** Lo que funcionó: etiquetas con
    línea guía sobre el propio diagrama, un conteo visible («4 de 12»), filas numeradas con título y
    bajada, y rótulos de sección («CAPA 1», «CAPA 2»).
  - **Duración:** 26 → 36 s y 24 → 32 s. Secciones de 5–7 s, no de 3–4.
  - **Música:** `music.py` de la skill de carrusel sirve para un video de Remotion si se le escribe a
    mano un `timeline.json` con `bpm`, `duration`, `cuts` y `close_at`. Se entregan **MP4 con y sin
    música** y la música **requiere aprobación auditiva de una persona**.
  - **`ffmpeg` no viene en el entorno cloud:** `music.py` lo necesita para normalizar a LUFS. Instalarlo
    con `apt-get install -y ffmpeg` antes de generar música.
  - **Un gráfico persistente reducido detrás del texto estorba:** conviene sacarlo cuando entra la
    infografía, en vez de encogerlo.

- **2026-12-01** — **Ronda MKT 2 de enero 2027** y producción de los dos videos Remotion:
  - **Velo opcional en la Plantilla 01:** MKT pidió «un pequeño filtro negro atrás» en el #5, cuya foto
    es clara y dejaba el mensaje sin contraste. Se agregó la opción `"dim": 0.0–0.6` a
    `gen_month_ws.py → static_canvas`: es una **opción de la plantilla para cualquier post**, no una
    variante de diseño de una pieza. Enero #5 usa 0,28.
  - Foto de #9 cambiada a `Estudio_hidrogeologico.jpg`, que sí corresponde al copy (la de aluvión no).
  - **Videos producidos con Remotion** (repo `motion-graphics-ia`, rama `claude/enero-2027-videos`):
    `idiem-soldaduras` (vertical 1080×1920, 26 s) e `idiem-cuenca` (1080×1080, 24 s, **sin foto de
    fondo** por pedido de MKT). Ambos reutilizan el andamiaje de `idiem-controversias`.
  - **El repo de Remotion también tenía ramas sin fusionar:** `idiem-controversias` y `idiem-aluviones`
    viven en `claude/charming-newton-hvt1kx`, no en la rama por defecto. Antes de partir un video nuevo,
    revisar las ramas de ese repo igual que en el de contenidos.
  - **`ffmpeg` no está suelto en el entorno cloud:** para sacar cuadros de QA usar
    `npx remotion still <Composición> qa/fN.png --frame=N`, no `ffmpeg -ss`.
  - QA visual del vertical: el primer render dejaba el gráfico persistente encima de las tarjetas del
    cierre y mucho espacio muerto abajo. En 9:16 hay que revisar **choques entre capas persistentes y
    escenas finales**, que en 1:1 no aparecen.
  - Un diagrama animado que podría leerse como mapa (cuenca, territorio) se declara **esquemático** en
    el README del proyecto y en la traza: no representa geografía real.

- **2026-12-01** — **Ronda MKT 1 de enero 2027** (8 piezas). Aprendizajes que aplican a los meses siguientes:
  - **El mensaje de la pieza estática debe caber dentro del círculo rojo:** en la práctica, líneas de
    **máximo ~19 caracteres**. «también se inspecciona.» (23) y «todas las especialidades.» (25) se salían.
    La bajada también corta en dos líneas pasados ~62 caracteres.
  - Fotos pedidas por MKT: #5 `profesionales_idiem_edificio_terremoto`, #7 `hospital_el_salvador.jpg`,
    #8 `estructuras_peritajes_domo_mineria_dron`, #9 `aluvion2`, #11 `Sonda_Prospecciones_Geotecnicas`.
  - **Revisar la orientación de la foto antes de usarla:** `generica_idiem_vigas_acero` venía rotada 90°
    y sin EXIF de orientación, así que nada la corregía sola.
  - **`hospital_el_salvador.jpg` mide 653×431**: insuficiente para una pieza de 1080×1080 (se amplía 2,5×).
    El problema de las fotos del Drive no es solo que pesen de más: varias pesan de menos.
  - #4 regenerado por pedido de MKT («plantear otro contenido»): de agua potable rural a susceptibilidad
    aluvional de quebradas. Al salir el único caso nombrable del mes, el arquetipo `evidence_learning`
    se queda sin sustento y el mes pasa a 7 arquetipos distintos.
  - Video #6: MKT pide «muy visual y dinámico, explicativo y fácil de entender» → cortes de 2–3 s,
    el objeto como protagonista y el texto reducido a etiquetas.

- **2026-12-01** — Enero 2027 en DRAFT: 16 posts (8 estáticos, 6 carruseles, 2 videos Remotion),
  células IOM 5 · IPR 4 · IHA 4 · LMD 3. Entra la línea de Aguas (SRC-007) a la grilla mensual.
  Workstation: https://claude.ai/artifact/1hPhqLUm4UgGDDPch598qL
- **2026-12-01** — Fotos de enero: se revisó la librería completa del Drive (186 archivos). Hallazgos
  que sirven para los meses siguientes: **no existe ninguna foto de agua, río ni cuenca** (el post #9
  va con placeholder); no hay foto de mecánica de rocas (se repite la de oct #6); y **elegir fotos por
  el nombre del archivo es poco fiable** — `profesional_idiem_azotea_especialidades` son colectores
  solares y `contension2` es una barrera aluvional, no un muro minero. Mirar la foto antes de asignarla.
- **2026-12-01** — Un sujeto al centro de la foto hace imposible la regla del anillo (#13): se resuelve
  recortando fuera de la cara con `pos`, no moviendo el `side`.
- **2026-12-01** — Un mes de 16 piezas son 56 láminas y el HTML del workstation pasa de 16 MB, el tope
  de un artifact. `gen_month_ws.py` toma `--jpeg-quality` (86 por defecto; enero se publicó en 76, sin
  diferencia visible). Ojo: el PNG que descarga MKT se re-codifica desde la imagen embebida.

- **2026-12-01** — **16 posts al mes (4 semanales), regla permanente desde enero 2027** (pedido del usuario).
  Límites de `config/editorial_diversity.json` prorrateados y aprobados: `max_posts_per_archetype` 2 → **3**,
  `max_posts_per_cta_type` 3 → **4** (`max_posts_per_hook_type` queda en 3), `month_target_posts` 12 → **16**;
  `config/planner.json`: `default_target_count` 12 → **16** y `cadence_per_week` → **"4"**. Motivo: con 16 posts
  los topes de 12 eran infactibles — solo 5 `cta_type` son usables sin evento ni recurso descargable (5 × 3 = 15 < 16)
  y `evidence_learning` está acotado a 1 por mes por la regla de un solo caso nombrado.
- **2026-12-01** — Decisiones MKT para enero 2027: diciembre se toma como cerrado para recencia (solo Navidad
  y Año Nuevo siguen abiertos); **LMD se repite cambiando foco, tono y estilo** respecto de oct/nov manteniendo
  su proporción (3 de 16); **la línea de Aguas (SRC-007) entra a la grilla mensual**, ya no como extras.
- **2026-12-01** — **Lección de proceso:** la estructura v1 de enero se propuso sin correr
  `PYTHONPATH=src python -m idiem.preflight` (paso 0 de `docs/14_PLAYBOOK_PRODUCCION.md`), así que se planificó
  sin ver 4 ramas no integradas (diciembre completo, extras de noviembre, el propio playbook, el registro de
  producción y la línea de Aguas). Resultado: 6 choques directos con diciembre, 5 de riesgo alto y 1 bloqueado
  sobre 16 posts. Es el **mismo error del 28-10 con los extras de aluviones**. El preflight no es opcional ni
  para planificar: se corre **antes** de proponer temas, no solo antes de producir.
- **2026-12-01** — Fotos de salud agotadas: tras diciembre quedan solo `PHO-0058` y `PHO-0085` (genéricas) fuera
  de cooldown. `PHO-0067` (nov) y `PHO-0082`, `PHO-0053`, `PHO-0083`, la foto MKT de edificio de salud y
  `hospital_chiloe` (dic) están en cooldown de 3 meses. Un mes con 4 posts IHA necesita fotos nuevas del Drive.

- **2026-08-24** — Post 1 → foto acuerdo/ejecutivos; post 3 → foto pixelada cambiada
  (casco+tablet); post 9 → hospital distinto; post 11 → edificio en construcción.
- **2026-08-28** — Ronda MKT (Kike):
  - Posts 1, 2, 5, 7: copy reescrito (versiones de MKT como oro).
  - Post 2 (carrusel): orden de láminas — incendios antes que fallas estructurales.
  - Post 5: quitar "Salud sin Daño"; Green Hospital = certificación propia; ISO 50001;
    overlay del sello Green Hospital (esquina inf-der), misma foto de fondo.
  - Post 7: foto propia `equipo_acustica_FA-1`; sumar "estudio de impacto" y "D.D. 14/24".
  - Post 8: foto propia `Tuberia_HDPE_END_ACERO4`.
  - Post 9: foto de acuerdo/apretón de manos (contexto profesional).
  - Post 11: mantener foto actual (Costanera).
  - Post 12: la soldadura se inspecciona por muestreo (no "cada soldadura verificada");
    se califica al soldador, no la soldadura.
  - Nuevo post 13: saludo Fiestas Patrias (institucional).
- **2026-08-31** — Ronda MKT (Kike), aplicada desde el ws-state de la workstation:
  - Post 3: copy → "pocas cosas **afectan** tanto" (antes "duelen"); foto propia de
    librería `generica_planos_arquitectos_casco` (arquitectos revisando planos + cascos).
  - Post 6: foto propia de librería `estructura_andamio_minera` (andamiaje industrial/minero;
    reemplaza vigas de acero).
  - Post 9: foto propia de librería `generica_ejecutivos_casco_acuerdo` (apretón de manos /
    acuerdo, con casco y planos; reemplaza la versión "construccion").
  - Post 10: copy → "una falla en un **activo** crítico" (antes "equipo rotativo").
  - Post 11: copy reescrito (versión MKT como oro) — "la calidad debe demostrarse con
    evidencia técnica"; se lista control técnico (suelos, hormigones, asfaltos, END en
    soldaduras), resistencia al fuego y peritajes; acreditación INN + Registro Oficial MINVU
    "dentro de sus alcances" + ISO 9001.
    - **Nota CTA:** MKT escribió "Conversemos en **idiem.cl** 👉" (sin `https://`). Se respetó
      su texto literal (MKT es la autoridad de tono). El estándar sigue siendo
      `https://idiem.cl`; confirmar con Kike si debe normalizarse.
  - Fotos: son fotos propias de la **librería de Drive de IDIEM** (no stock ni IA); trazan a
    su archivo por `viewUrl`. Bajadas, reescaladas (lado corto ≈1200px, JPEG q86) e incrustadas
    en `assets/month/pNN.jpg`.
  - **Nueva regla dura: copy ≤ 900 caracteres** (ver sección "Estilo y tono"). Al fijarla,
    quedaron **sobre el límite** los posts **1 (1075), 2 (1013), 5 (1028)** y el **4 (900,
    justo)** — son copies aprobados por MKT en rondas previas. Pendiente: recortarlos con
    visto bueno de Kike (no se tocan sin su aprobación por ser "oro").
- **2026-09-03** — **Contenidos de octubre 2026** (12 posts, artefacto nuevo):
  - Memoria de contenidos aplicada: se leyó `content/archive/2026-09.json` y se excluyeron sus
    12 `knowledge_id`. Mix por célula **IOM5 / IPR4 / LMD2 / IHA1** (aprobado por Kike) para poder
    rotar todos los subtemas: IHA solo tiene "ingeniería contractual" fresca y LMD solo "geotecnia
    y rocas" fresca, así que se apoyó en IOM/IPR (canteras profundas).
  - **Efemérides dentro de los 12** (trazan a 2A.2): Día de la Arquitectura (5-oct, IPR-018
    sustentabilidad), Reducción del Riesgo de Desastres (13-oct, IOM-047 integridad, carrusel) y
    Día del Geólogo (17-oct, LMD-004 geotecnia). El del Geólogo se redactó **como saludo** a la
    profesión + contenido de mecánica de rocas (pedido de Kike).
  - **Geotecnia / Triaxial (LMD-004, LMD-007):** copy SIN superlativos ni rankings — 2A.2 bloquea
    "único de Chile y Sudamérica", "el más grande del mundo", "tercero a nivel mundial", "primer y
    mayor laboratorio", "pioneros". Sí es publicable el núcleo técnico ("Triaxial para grandes
    partículas, desarrollado con ingeniería propia"). Confiabilidad (IOM-065): sin "reconocido en
    Chile y el mundo / rigor y excelencia".
  - **Ronda 2 (Kike):** se reemplazó el post de incendios (IPR-019) por **peritaje de componentes
    metálicos (IPR-002)** para eliminar el solape de subtema con septiembre; quedan **4 carruseles**
    (integridad/RRD, Triaxial, componentes metálicos, cumplimiento normativo); y **todos los posts
    llevan foto** de la librería de Drive de IDIEM.
  - Los 12 copies pasan `ingest_draft` sin violaciones y todos ≤900 caracteres (rango 638–861).
  - **Fotos (todas de la librería de Drive de IDIEM):** una por pieza, bajada y reescalada
    (~1200px lado corto, JPEG q86) a `assets/month/2026-10/pNN.jpg`. Trazan por `viewUrl` en
    `PHOTO_SUB`. Ej.: puentes → `estructuras_peritajes_puente_cortez` (coincide con el estudio del
    Puente Cortés citado en el copy); Triaxial → `Equipo_trixial_gigante`. Las de septiembre se
    preservaron en `assets/month/2026-09/`.
  - **Nota técnica:** `COPY` pasó a estar **keyed por `knowledge_id`** (no por `content_id`), para
    que el copy no se rompa cuando cambian los `seq` al reordenar/insertar piezas.
- **2026-09-04** — **Ronda MKT (Kike): octubre demasiado parecido a septiembre.** Kike marcó
  cambios en la workstation y pidió cortar posts/claims/CTAs similares entre meses. Aplicado:
  - **CTAs y ganchos diversificados** en los 12 (rotando las 3 variantes de marca; septiembre
    usaba casi siempre "¿Necesitas…? Conversemos en idiem.cl 👉"). Ver regla nueva arriba.
  - **Fuera por similitud:** contractual (IHA-002, ya trabajado en sept), integridad estructural
    (IOM-047, casi calcaba el peritaje estructural de sept) y confiabilidad se replanteó.
  - **Nuevos temas frescos:** control de productividad (IOM-019) y tecnología/I+D del hormigón
    (IOM-017). **OJO:** 2A.2 solo los **nombra** (sin detalle), así que sus posts van a **alto
    nivel**, sin inventar ensayos ni cifras. Confiabilidad (IOM-065) se mantuvo con ángulo de
    **equipo multidisciplinario** (metalurgia/mecánica/química), distinto del peritaje de
    componentes (IPR-002).
  - **Día del Geólogo (LMD-004):** reescrito como **saludo institucional** (importancia de los
    geólogos), sin detallar servicios.
  - **Mix del mes: IOM6 / IPR4 / LMD2** (IHA queda fuera: su única cantera fresca era contractual).
    **4 carruseles:** Triaxial, componentes, cumplimiento y rehabilitación (4 etapas).
  - **Límite de inventario 2A.2 (importante):** tras septiembre (12) + octubre, la biblioteca casi
    no tiene subtemas nuevos bien documentados. Para meses futuros conviene **pedir insumos** a
    IDIEM (hormigón, productividad, etc.) o planificar **menos posts** por mes.
  - **Fotos:** no existía `generica_geologo` en la librería → se usó `sondaje_relave` (geología de
    terreno); `generica_estructura_acero` no descargaba → se usó `generica_idiem_vigas_acero`
    (mismo tema, vigas de acero).
- **2026-09-04** — **Ronda de fotos exactas (Kike) + historial de cambios.** Kike subió
  `generica_geologo` al Drive y pidió aplicar las fotos exactas que había marcado.
  - **Aplicadas:** geólogo (LMD-004, seq 3) → `generica_geologo`; tecnología de la construcción
    (IPR-016, seq 5) → `generica_arquitectura-construccion-bim2`. Bajadas del Drive, reescaladas y
    horneadas a `assets/month/2026-10/p03.jpg` y `p05.jpg`; `PHOTO_SUB` actualizado.
  - **Anillo rojo configurable por post (`SIDE` en `gen_workstation.py`):** el geólogo usa el anillo
    a la **derecha** (59%) para dejar la **cara despejada** (pedido explícito: "el círculo rojo no
    debe tapar a la persona"). Regla: cuando el sujeto llena el encuadre, mover el anillo al lado
    contrario a la cara.
  - **Historial de cambios (`APPLIED_LOG`) poblado — OBLIGATORIO.** Cada tarjeta debe mostrar el
    bloque "Historial de cambios aplicados (N)" como en septiembre. Octubre había quedado vacío
    (el `<details>` no se renderiza si el log está vacío); ahora las 12 tarjetas lo llevan. **Todo
    artefacto de workstation debe incluir el historial poblado.**
  - **`generica_estructura_acero` (8,28 MB) NO descargaba** por el conector de Drive: la sesión
    expira en cada intento (~10 intentos). Los archivos livianos sí bajan (geólogo 4 MB, BIM
    0,5 MB). Regla operativa: **archivos de Drive > ~6 MB fallan; pedir versión comprimida
    (≤5 MB).** **Resuelto:** Kike re-subió `generica_estructura_acero_low.JPG` (1,57 MB); bajó sin
    problema y quedó aplicada en **#12 (rehabilitación)** — celosía de acero galvanizado (reemplaza
    a `generica_idiem_vigas_acero`).
  - **DB del tablero:** notas de foto aplicadas (geólogo, BIM, estructura_acero) borradas para
    limpiar los flags.
- **2026-09-07** — **Ajustes finos (Kike) sobre el tablero.**
  - **#3 Geólogo (gráfica):** el título central pasa a **"Feliz día del Geólogo"** y se **retira el
    kicker** "Día del Geólogo" (antes: kicker "Día del Geólogo" + "Gracias, geólogos.").
  - **#5 Tecnología de la Construcción (foto):** cambiada de BIM a **`generico_construccion_edificio_obra`**
    (obra en altura, grúas torre). Baja bien del Drive (3,3 MB).
  - **#9 Cumplimiento normativo (copy):** gancho **reformulado** — el original ("Incumplir la normativa
    no siempre se nota…") daba a entender que se puede incumplir. Nuevo foco: una **brecha** puede pasar
    desapercibida hasta que una auditoría/falla la deja en evidencia. **Regla:** en cumplimiento, hablar
    de detectar brechas/no conformidades, nunca insinuar que saltarse la norma es viable.
- **2026-09-07** — **Refactor de diversidad editorial.** Se agregó el motor de diversidad
  (ver `docs/13_MOTOR_DIVERSIDAD_EDITORIAL.md`): huella editorial por pieza, novedad vs historial,
  historial en el drafting, QA editorial (PASS/WARNING/FAIL) y cobertura por célula. Objetivo:
  no repetir **claim/pain/hook/arquetipo/CTA** aunque cambie el `knowledge_id`. Umbrales en
  `config/editorial_diversity.json`. **Factualidad manda sobre diversidad** (sin inventar; Sales
  Intelligence/performance no son hechos; CONTENT_GAP intacto).
  - **Longitud — fuente de verdad:** ahora es EJECUTABLE en `config/editorial_style.json → length`
    (en **caracteres**: tope duro 900; el rango preferido 650-850 de esta fecha quedó **reemplazado** por el objetivo 820–880 aprobado por MKT el 30-09-2026). Se retiró la regla en palabras (110-170)
    que colisionaba. **Si este documento discrepa con ese archivo, manda el archivo.**
  - **Diagnóstico octubre (QA automático):** el sistema detecta solo la concentración editorial —
    CTA `contact` ×9/12, arquetipo `problem_solution` ×5, hook `insight` ×5, visual `infrastructure`
    ×5, solo 4 arquetipos distintos. Aprendizaje: **variar el `cta_type` (no solo la frase) y rotar
    arquetipos/hooks** en la próxima grilla. Reporte fijo en `content/archive/2026-10.editorial_qa.md`.
- **2026-09-21** — **Ronda MKT (Kike) sobre el tablero de octubre — posts seleccionados.**
  - **#9 Cumplimiento normativo (carrusel, lámina 02):** el cuerpo pasa a **"Verificamos el
    cumplimiento frente a marcos normativos aplicables."** (antes "marcos estructurales") y el título
    de la lámina se ajusta a **"Marcos normativos"** para no dejar título estructural con cuerpo
    normativo. Sigue el foco de detectar brechas, sin insinuar que saltarse la norma sea viable.
  - **#13 Acústica (carrusel):** portada con **nuevo título** —"Conoce las nuevas exigencias
    acústicas para la construcción y locales de ocio nocturno."— (se baja el cuerpo del titular con
    `title_size` porque el texto es largo). **Foto de fondo DIVIDIDA en TODAS las láminas** (cierre
    incluido, con velo reforzado para legibilidad): mitad izquierda `generica_obra_construccion_edificio`
    (obra), mitad derecha `ruido_acustica_discotec` (ocio nocturno). Se compone un `p13.jpg` 1080²
    con las dos fotos de librería y se retira la foto por-lámina anterior (`p13_s3`). Regla de diseño
    reutilizable: `CIERRE_PHOTO` habilita foto en el cierre de un carrusel concreto sin tocar los demás.
  - **#13 Acústica (foto, 2ª pasada):** la mitad derecha (`ruido_acustica_discotec`) se veía muy
    oscura bajo los velos; se **aclara** al componer `p13.jpg` (brillo ×1.42, contraste ×1.06,
    saturación ×1.05); la mitad izquierda (obra) se mantiene sin tocar. Aprendizaje: al dividir una
    foto, igualar la exposición de ambas mitades porque los velos del carrusel oscurecen aún más.
- **2026-09-24** — **Ronda MKT (Kike) sobre el tablero de octubre.**
  - **#8 Peritaje de componentes metálicos (carrusel):** foto cambiada a **`ensayo_aceros2`** (técnico
    IDIEM mecanizando una probeta metálica). La anterior (`planta_aceros`) era una maestranza de acero
    estructural y no calzaba: las fallas peritadas son de **componentes mecánicos**. La lámina 03
    "Pavimento en autopistas" se reemplaza por **"Evidencia para decidir"** (frase ya aprobada del copy;
    KB-IPR-002 sólo respalda peritajes a pernos, ejes, engranajes y tuberías + pavimento, así que no se
    agregan métodos nuevos) y se retira también la mención a pavimentos del copy. **Regla:** en peritaje
    de componentes, la foto debe mostrar piezas/ensayos mecánicos, no estructura ni pavimento.
  - **#1 Ingeniería contractual (copy):** se incorporan las ediciones de MKT hechas en el tablero:
    "inconsistencias durante la ejecución de la obra" y viñeta "Diagnóstico contractual y de ejecución
    de la obra.".
- **2026-10-01** — Ronda MKT noviembre (workstation):
  - Fotos elegidas por MKT: #1 `tranque_caren4`, #2 `aeroporto_stgo`, #4 `generica_hospital`,
    #7 `generico_modelado_estructura`, #10 `Tuberia_HDPE_END_ACERO1`, efeméride `metro_stgo`.
  - #2: carrusel y copy reformulados hacia "laboratorio en obra" con el caso del aeropuerto.
  - #6: sin aeropuerto → servicio genérico de ingeniería contra incendios (ancla KB-IPR-019).
  - #5: edición de copy de MKT (salto de línea tras el gancho).
  - Carruseles #2, #5 y #10: bajadas reescritas con relevancia y propuesta de valor (pedido MKT:
    "los mensajes del carrusel no dicen nada relevante"). #7 foto → `modelado_bim`.
- **2026-10-05** — Ronda MKT noviembre (2): #1 profundizado (24/7, crece, razones del monitoreo);
  #5 SIM con monitoreo al final (lámina propia) + copy de MKT; #9 productividad → revisión de
  cumplimiento normativo (KB-IOM-016); #10 lámina 2 ajustada. Aprobados: 2, 3, 6, 7, 8, 11 y efeméride.
- **2026-10-13** — #5 SIM: primer video (método propio de zoom/fundido sobre PNG) **rechazado por MKT**; se
  regeneró con la skill `video-carrusel-idiem` (38 s, en capas, con y sin música). Ese método queda vigente.
- **2026-10-14** — MKT comparte 6 presentaciones de especialistas (incendio en industria/minería/hospitales,
  controversias hospitalarias, vulnerabilidad estructural y ENE en hospitales, RIC en salud). Registradas
  en `docs/11_FUENTES_EXPERTAS_Y_BANCO_DE_TEMAS.md` con 22 temas candidatos (17 de Salud/IHA).
- 2026-10-14 · Post especial de reconocimiento (Leonardo Massone, Top 2% más citados, Ingeniería Civil):
  pieza institucional fuera de grilla, no traza a knowledge_id. Plantilla `design_system/gen_post_reconocimiento.py`
  (data en `config/especiales/`). Los rankings de terceros sobre personas se informan tal cual, sin superlativos
  sobre IDIEM (GR-04); la fuente de la lista (Stanford University y Elsevier) va en la gráfica — confirmada por MKT 15-10.
- **2026-10-19** — #1 relaves: **el servicio IDIEM es la instrumentación del tranque PARA su monitoreo, no
  el monitoreo.** En copy y gráfica, IDIEM instrumenta/habilita el monitoreo a distancia; nunca "monitoreamos".
- **2026-10-19** — Noviembre: **todas las piezas programadas**; **#4 (ingeniería contractual, Salud) publicado**
  con el copy final de MKT (1083 caracteres: excepción al tope registrada, pendiente confirmar con MKT si el
  tope de 900 sigue siendo regla dura). Integración de ramas: memoria única en `content/archive/` y taxonomía
  única de MKT en el motor de diversidad (ver `docs/13_MOTOR_DIVERSIDAD_EDITORIAL.md`).
- **2026-10-19** — Decisiones MKT para todos los meses: (1) el largo de 900 caracteres pasa a ser **referencia
  flexible** ("más o menos si es necesario"; el QA avisa y se registra el motivo); (2) saludos, efemérides y
  reconocimientos usan `institutional_or_occasion`, fuera del conteo de arquetipos; (3) las piezas nuevas se
  renderizan con **Montserrat incrustada** (`design_system/brand_fonts.py`, pesos 400–800).
- **2026-10-19** — **Elección de herramienta de video** (ver `CLAUDE.md` § Videos para LinkedIn): carrusel/post
  aprobado → skill `video-carrusel-idiem` (sin cambios); formatos que esa skill no cubre (video grabado,
  subtítulos, cifras/mapas animados, 9:16 o 16:9) → Remotion (repo privado `motion-graphics-ia`). Prueba:
  el carrusel SIM portado a Remotion difiere < 0,1 % de píxeles del pipeline oficial. Primer video de
  cada formato nuevo pasa por MKT. Verificación de licencia de Remotion omitida por decisión del usuario
  (19-10-2026); no bloquea la publicación.
- **2026-10-19** — **Cruce sitio web vs 2A.2** (`docs/12_CRUCE_WEB_VS_2A2.md`): 2A.2 prevalece sobre el sitio.
  MKT decide: (1) **VERIFY = disponible**: los servicios del sitio se pueden planificar y redactar marcados
  VERIFY; se validan al aprobar el post que los usa o con las correcciones de MKT; (2) productividad **no se
  bloquea**: activa en VERIFY; (3) mediciones eléctricas de pisos conductivos (NCh4/2003) → célula Infra
  Hospitalaria, disponible en VERIFY.
- **2026-10-19** — **Formato de entrega (usuario):** cada mes lleva **su propio artefacto workstation**; los posts
  nunca se entregan como texto en el chat. Diciembre: https://claude.ai/artifact/LQbvx2h518ZtzvDppGHc1m
  (generador `design_system/gen_month_ws.py`, ahora con varias piezas extra por mes y videos por producir).
- **2026-10-19** — Ronda MKT diciembre (workstation): fotos #1 `construccion_hospital_queilen`, #2 `generico_faena_minera`,
  #3 ripios, #12 `hospital_chiloe` (MKT puede reusar fotos de meses previos); #15 «AÑO NUEVO 2027» → «¡Feliz año nuevo!».
  **Videos dinámicos y atractivos** (pedido MKT): #4 con Remotion (`motion-graphics-ia/idiem-controversias`, 38 s, primer
  video de ese formato → aprobación MKT) y Navidad con la skill de carrusel + **capa festiva opcional** (`photo.sparkles`:
  luces que titilan y destellos; solo cuando MKT la pide). Navidad usa una imagen **generada con IA** elegida por MKT: el
  casco trae un logo "idiem™" que no es el vectorial oficial (pendiente confirmar con MKT).
- **2026-10-19** — Ronda MKT videos (2): **"quiebra" no se usa** en contenidos de controversias (suena a quiebra de la
  empresa): en el #4 pasó a «El plan se rompe». Videos **más dinámicos y con cortes más rápidos** (#4: 38 → 28 s;
  Navidad: 22 → 16 s, rehecho en Remotion con autorización de MKT) y **música chill house** (Navidad con toque navideño:
  `music.py --xmas`). Música requiere aprobación auditiva.
- **2026-10-28** — Extras noviembre por contingencia de aluviones (SRC-008/009, célula IPR validada por MKT):
  extra A (3-nov) **video en Remotion** (`motion-graphics-ia/idiem-aluviones`, 26 s, música chill house) y extra B
  (19-nov) carrusel. Pedidos MKT: (1) video **más gráfico que texto y con cortes más rápidos**, en Remotion, con el
  video #4 de diciembre como referencia; (2) **siempre un workstation** para los posts, con los mismos botones y
  funciones que oct/nov/dic (extras: https://claude.ai/artifact/R1rcK8fijy8f6HLMnjVBAB, `gen_month_ws.py --set`);
  (3) **carruseles con la Plantilla 02 estándar** (misma foto en todas las láminas, velo, número rojo, ícono, barra roja,
  título con caja roja, cierre de marca): no inventar variantes de diseño por post.
- **2026-10-28** — **Nueva fuente SRC-007** (División de Aguas, servicios MOP–DOH y Ley 21.094): 17
  afirmaciones (C01–C17) y 5 temas candidatos (TOP-030 a TOP-034) en `config/topic_bank/expert_sources.json`.
  Célula IPR solo propuesta; capacidades hídricas en VERIFY hasta validación de MKT.
- **2026-10-28** — MKT valida SRC-007: servicios de Aguas vigentes y comunicables (C01–C03 SAFE), célula
  IPR confirmada y nombres de proyectos/mandantes autorizados (C04–C07 SAFE). Ley 21.094 sigue VERIFY.
- **2026-10-28** — MKT: la **Ley de Universidades (21.094) no se toca en RRSS** → SRC-007#C08–C12/C14
  DO_NOT_PUBLISH, TOP-034 descartado y evidencia auxiliar `MECANISMO_CONTRATACION` (AUX-010…016) bloqueada
  por config. Cifras institucionales (800+, 450.000, 540) confirmadas vigentes. Plazo "1 mes (?)", lista de
  organismos y superlativos se mantienen fuera del copy.
- **2026-11-02** — Ronda MKT diciembre (3): aprobados #2, #4, #5, #6, #9, #10, #12. Aprendizajes: **un post, un tema**
  (#11 mezclaba inspección de acero y peritaje de falla → solo elementos estructurales de acero); evitar redundancias del
  tipo «integridad estructural a estructuras…» (#3); en **suelos**, hablar del **tipo de suelo** y su comportamiento
  (#13); en saludos, **«colaboradores»** en vez de «equipos»; Navidad = pieza **conmemorativa del año** (montaje con fotos
  de la librería ya publicadas, sin cifras). #1: título «Diagnóstico de vulnerabilidad sísmica de elementos secundarios».
- **2026-11-02** — Curso AICE «Diseño Sísmico de Edificios de Hormigón Armado: Actualización NCh433 y NCh430» (19-11 al
  04-12): 2 piezas de evento (anuncio + inicio) con Leonardo Massone como profesor; **sin precios** (pedido MKT); link de
  inscripción de AICE; datos del texto oficial del curso entregado por MKT; sin «destacada trayectoria» (GR-04). Plantilla
  de pieza con persona (la del Top 2%). Workstation: https://claude.ai/artifact/LigrxSyBN5xrf4qukG4f6Z
- **2026-11-03** — Curso AICE: **no destacar la NCh433** en piezas de Leonardo Massone (esa norma es una sola clase y la dicta
  Fabián Rojas); en las piezas con persona, si MKT lo pide, **todo el texto al mismo tamaño** (sin dato grande: `cifra` vacía).
- **2026-11-03** — Navidad (MKT): el claim del año debe tener peso («Un año de ciencia e ingeniería al servicio del país»,
  basado en el mensaje institucional validado; «Un año construyendo juntos» «suena a poco»); en saludos, **clientes
  primero**, luego colaboradores; el video de cierre de año muestra **fotos de colaboradores** (MKT compartió 5 en el chat:
  `design_system/assets/month_2026-12/equipo_navidad/`); música **más navideña** (`music.py --xmas --xmas-level 2`).
- **2026-11-04** — 2° Congreso Nacional del Hormigón (Centro de Innovación del Hormigón UC, 11-nov): pieza de evento con la
  ponencia de **Claudio Olate** (especialista en Hormigones, División Hormigones Ingeniería) «Áridos Reciclados de Hormigón
  Endurecido como Reemplazo de Áridos de Origen Natural en Mezclas de Hormigón». 2A.2 no respalda capacidades IDIEM en áridos
  reciclados: el copy informa la ponencia, sin resultados ni capacidades. Workstation: https://claude.ai/artifact/UfBNL573ep2EMZiKSwextM
- **2026-11-10** — Seminario «Nueva NCh430: 16 años de conocimiento después del 27F» (DIC U. de Chile, ACHISINA, AICE Chile,
  ACI Chile Chapter; lunes 16-nov 18:20, Auditorio Enrique d'Etigny): pieza de evento con **Leonardo Massone** como relator.
  MKT pidió **variar la gráfica**: la plantilla de pieza con persona suma `layout: "espejo"` (retrato a la izquierda, panel a la
  derecha) y `fecha_box` (cuadro rojo con día y mes); son opciones de la plantilla para todos, no una excepción del post. El texto
  del afiche está en voz de los organizadores («Te invitamos…»): IDIEM no organiza, así que el copy informa la participación.
  El afiche solo trae QR: **falta URL de inscripción**. Workstation: https://claude.ai/artifact/LJH8aXJ5RtRntVLPsqvde2
- **2026-11-16** — Navidad y Año Nuevo (MKT): **IDIEM no es empresa de ingeniería, sino de ensayos, laboratorios de
  estructuras y materiales; IDIEM no construye** (regla permanente, ver "Piezas institucionales"). Navidad: «Un año de
  ciencia e ingeniería al servicio del país» → **«Un año más al servicio del país»**; cierre → **«Les deseamos una feliz
  Navidad.»**; clientes: «Por confiar en nuestros ensayos, laboratorios e inspecciones.»; montaje 2026 con fotos de
  ensayos/laboratorio/terreno (`design_system/assets/month_2026-12/montaje_2026/`). Año Nuevo: «Gracias por construir con
  nosotros» → **«Gracias por su confianza»**; foto de territorio (profesional IDIEM en Isla de Pascua).
- **2026-11-17** — MKT confirma la **excepción**: los nombres de servicio de 2A.2 con "ingeniería" se mantienen
  (p. ej. #2 dic «ingeniería y evaluación de riesgos de incendios»); la regla de posicionamiento rige la identidad
  institucional, no los nombres de servicio.
- **2026-11-17** — Año Nuevo (MKT): el texto de la imagen debe **agradecer el trabajo del año y mirar con optimismo al
  próximo (muchos proyectos)**: emotivo, agradecido y positivo, **tratando de tú** («Gracias por este año juntos.» · «Por
  tu trabajo y tu confianza. ¡Vamos por un 2027 lleno de nuevos proyectos!»). Foto: **equipo IDIEM posando**, con el
  énfasis en las personas y no en el recinto (letrero del hospital fuera del recorte).
- **2026-12-14** — Navidad y Año Nuevo (MKT, notas en el workstation de diciembre): **en los textos, primero los
  clientes y después los colaboradores, de lo externo a lo interno**. Amplía la regla del 03-11 (que valía para los
  saludos) a todos los textos de la pieza: copy, láminas y bajadas. Aplicado: #14 abre con «clientes que confían en
  nuestro trabajo y colaboradores que ensayan, inspeccionan y estudian» (antes «equipos… y clientes»); #15 pasa a
  «Gracias a nuestros clientes y colaboradores…» y la bajada de la pieza a «Por tu confianza y tu trabajo.»
  ([Inferencia] el orden de la bajada no venía explícito en la nota; se aplicó el mismo criterio y MKT puede revertirlo).
  Año Nuevo #15: foto → **IMG_1748** de la librería de Drive (edificio institucional de IDIEM con la bandera), recorte
  cuadrado centrado en el acceso; reemplaza la foto del equipo en terreno del 17-11. La original es **panorámica
  1200×606**, así que el recorte cuadrado queda en 606×606 para una pieza de 1080×1080: si existe el original en mayor
  resolución, conviene pedirlo. El video de Navidad no cambia: ya decía clientes y después colaboradores.
- **2026-12-15** — Navidad y Año Nuevo (MKT, notas en el workstation). Navidad #14: en el video, «Gracias a nuestros
  clientes · **Por confiar en nosotros**» y «Por el trabajo de cada día en **laboratorios, estudios y proyectos**»;
  MKT editó el copy de LinkedIn en el workstation (queda literal). Montaje del año: salen triaxial (1) y edificio de
  salud (7), cambia la foto 3 (profesional con planos); entran **tranque Carén**, **pieza Lab Minero Digital**,
  **pieza Infra Pública Resiliente** y **domo minero con dron**. Como esas imágenes son de formatos y estilos
  distintos (dos son piezas de marca con anillo rojo, no fotos), MKT pidió **otra forma de mostrarlas**: la grilla
  cuadrada 4×2 se reemplaza por **dos bandas horizontales que derivan en sentidos opuestos**, con cada imagen entera
  en su proporción (`montage.rows` / `steps[].rows` con `{src, ar}` en `idiem-navidad/src/navidad.json`). Es un
  mecanismo de la plantilla de video, no una variante de un post: sirve para cualquier mezcla de horizontales,
  cuadradas y verticales. Año Nuevo #15: título de la pieza → **«Feliz 2027»** (kicker «GRACIAS POR ESTE AÑO» para no
  repetir el saludo), bajada reformulada y copy reescrito para no repetir la frase de agradecimiento del post de
  Navidad ni el cierre «entregar, desde nuestros ensayos y laboratorios…, información técnica confiable para decidir».
  Mosaico de colaboradores (00:13): entran **IMG_8426ALTA** (foto grupal, reemplaza la foto 3) y los retratos
  **CBR 1067, 0734 y 0568** (reemplazan las fotos 6, 7 y 8); el mosaico pasa también a las dos bandas horizontales,
  porque los retratos son verticales y la grupal horizontal y el recorte cuadrado los destrozaba. Las versiones
  originales pesaban 12–14 MB y el conector de Drive corta en 10 MB: MKT subió copias comprimidas (0,9–1,8 MB, mismo
  nombre terminado en «2»). **Regla operativa:** cuando una foto de la librería pase de ~6 MB, pedir a MKT una versión
  comprimida en vez de buscar rodeos. Copy de LinkedIn de Navidad: MKT confirmó la corrección de concordancia
  «una felices fiestas» → «**unas** felices fiestas».
  **Pendiente de criterio:** el cierre del video sigue diciendo «Les deseamos una feliz Navidad.» mientras el copy
  dice «felices fiestas»; informado a MKT, sin cambio hasta que lo definan.
- **2026-12-15 (2ª ronda)** — Navidad y Año Nuevo (MKT, notas en el workstation). **Bandas de imágenes aprobadas**
  como mecanismo de la plantilla de video. Regla nueva: **cuando varias imágenes se parezcan en estilo entre sí, hay
  que repartirlas y no dejarlas juntas** (en el montaje del año se separan las dos piezas de marca con anillo rojo,
  las dos camionetas y las dos tomas con dron; en el mosaico de colaboradores, los retratos y las dos fotos de
  feria). [Inferencia] MKT escribió «de forma aleatoria»; el orden nuevo se dejó **fijo en el proyecto** y no se
  sortea en cada render, para que el video sea reproducible y auditable — si MKT quiere otro reparto, se cambia a
  mano. Año Nuevo #15: la bajada de la pieza queda «Gracias por la confianza y el trabajo de este año. ¡Vamos por
  nuevos proyectos!» (la nota decía «en el título»; el título sigue siendo «Feliz 2027»). Copy reescrito por MKT y
  tomado literal: agradecimiento en dos párrafos separados, «A quienes necesitaron nuestra experiencia para resolver sus
  desafíos técnicos» («expertiz» corregido a «experiencia» con el visto bueno de MKT) y «gracias por el trabajo» en vez de «por el oficio» (466 caracteres).

- **2026-12-18 (5ª ronda de enero 2027)** — MKT dejó 12 notas en el workstation de enero. Tres (#4, #9, #12) decían
  «revisar con Marcelo Olivares» y el usuario pidió no tocarlas hasta tener sus ajustes: quedan en espera, sin
  programar. **Cuatro copies editados por MKT y tomados literales:** #1 «la obra civil se evalúa» → «**la
  infraestructura** se evalúa» (el párrafo ya venía de obra civil y repetía el término); #3 la segunda familia de
  ensayos pasa a «**Ensayos destructivos**: llevan **una muestra** de la unión a condiciones de carga» — la
  corrección importa dos veces, porque nombra bien la familia y porque lo que va a la máquina es una probeta, no la
  unión en servicio; #5 «peritajes de **fallas mecánicas y estructurales**» (orden invertido: el post habla de
  elementos mecánicos); #13 «ensayos que reproduzcan **las condiciones de trabajo reales** del hormigón» en vez de
  «lo que el hormigón va a vivir» (la metáfora no es voz de marca).
- **Regla factual nueva (MKT 18-12-2026, post #14):** **las mediciones y los ensayos ratifican el estado real de
  elementos y sistemas, no el comportamiento del edificio.** No escribir que un ensayo «confirma que el edificio se
  comporta como el proyecto prometió». La corrección se aplicó a la lámina 3 del carrusel **y al copy**, donde el
  mismo claim aparecía dos veces (párrafo de entrada y bullet 3), aunque MKT solo marcó la lámina: una restricción
  factual se repasa contra toda la pieza y contra la grilla, no solo donde la escribieron.
- **Video #6 (soldaduras), 00:09 — no cuantificar el muestreo.** MKT: «no incluir 4 de 12… cuánto se inspecciona o la
  frecuencia según el plan de inspección y ensayo». Sale el conteo «4 de 12» y sale también el **dibujo** que lo
  sostenía: el cordón pasa de 12 puntos contables (4 encendidos) a un cordón denso con **tramos marcados de ancho
  irregular**, que lee como «algunos tramos» sin proporción ni frecuencia. Lección de método: **una cifra prohibida
  no se borra solo del texto; hay que revisar si la gráfica la sigue diciendo.** El copy del mismo post ya decía «la
  pregunta útil no es cuántas soldaduras se revisaron, sino con qué plan» — el video contradecía a su propio copy y
  nadie lo vio en cuatro rondas. También se corrigió el kicker de la lámina, que seguía diciendo «vertical 9:16»
  desde antes de que MKT pidiera 1:1.
- **Nombre del documento:** MKT lo llama **plan de inspección y ensayo**. Se adoptó en el video (escenas 2 y 3) y en
  la lámina del carrusel de respaldo. El copy de #6 sigue diciendo «un plan de inspección», que MKT no editó.
- **#2, lámina 4:** MKT pidió «quitar desde *si algo quedó sin dueño…*». Se quitó exactamente esa frase y **no se
  escribió nada en su lugar**: la lámina queda con una sola frase, más corta que las otras tres. Si MKT quiere
  equilibrarla, lo pedirá.
- **#8:** láminas 3 y 4 invertidas — primero «Soporte de laboratorios», después «Alternativas de solución». Queda
  mejor encadenado: los ensayos respaldan el diagnóstico y recién entonces se comparan soluciones.
- **#10:** MKT pidió **cambiar el post** sin decir por cuál, y anotó que el nuevo hay que revisarlo con **Eli
  Parada**. No se inventó un reemplazo: la pieza queda marcada `VERIFY`, fuera de programación, y el tema se define
  con Eli Parada antes de redactar. El banco de respaldo de enero tiene TOP-023 y TOP-014 (IHA) disponibles.
- **Aprobados y programados el 18-12-2026:** #7 (14-01), #11 (21-01), #15 (28-01) y #16 (29-01), todos a las 09:00.
  Nota: #7 sigue con el `VERIFY` de la foto de 653×431 que se amplía 2,5× — aprobado el contenido, no la resolución.
- **Entorno:** tras reiniciar el contenedor, Remotion intentó descargar Chrome Headless Shell desde `remotion.media`,
  que el proxy no permite. Se renderiza con el Chromium ya instalado:
  `npx remotion render … --browser-executable=/opt/pw-browsers/chromium`.
- **2026-12-18 (6ª ronda de enero 2027)** — dos pedidos puntuales del usuario después de aplicar la ronda 5.
- **#3, alineación copy ↔ gráfica.** Al tomar literal la corrección de MKT («Ensayos destructivos»), la bajada de la
  pieza estática seguía diciendo «ensayos no destructivos y mecánicos»: la misma pieza decía dos cosas distintas. El
  usuario pidió cambiar **la gráfica** para alinear, y quedó «Uniones soldadas de HDPE · ensayos no destructivos y
  destructivos». **Queda abierta una tensión factual:** 2A.2 nombra las capacidades «Ensayos no destructivos en HDPE»
  (`KB-LMD-011`) y «Ensayos mecánicos en HDPE» (`KB-LMD-012`); «destructivos» es palabra de MKT, no de la base, así que
  el párrafo de servicio del copy mantiene la redacción de 2A.2 hasta que MKT confirme cuál manda. Lección: cuando una
  corrección de MKT cambia un término técnico, revisar **las dos capas** (copy y gráfica) y declarar si el término
  nuevo existe en 2A.2.
- **#10, reemplazo.** El usuario resolvió reemplazarlo con **TOP-023** («construir dentro de un hospital que sigue
  atendiendo», célula IHA, auxiliary `SRC-002#C12/#C05/#C10`, sin `knowledge_id`). Se mantuvo formato **carrusel**
  —aunque TOP-023 traía `format_hint: STATIC`— para no perder uno de los 6 carruseles del mes, y se eligieron
  `project_challenge` / `insight` / `knowledge` porque las opciones naturales rompían los límites: `scenario` habría
  dejado los hooks en 4 y `technical_question` habría repetido el arquetipo del #9 en posición consecutiva. Método:
  **un reemplazo de última hora se valida contra `diversity_check` antes de redactar**, no después. Sigue `VERIFY` y
  sin fecha hasta que Eli Parada revise el tema; la foto se reutiliza de la pieza retirada.
- **2026-12-18 (6b) — REGLA FIJA: la segunda familia de ensayos se llama SIEMPRE «ensayos destructivos», nunca
  «ensayos mecánicos».** Decisión del usuario, aplicable a todo copy y toda gráfica de aquí en adelante. Vale tanto
  para el bullet que explica la familia como para el párrafo de servicio. Se mantuvo además la corrección factual de
  MKT: lo que va a la máquina es «**una muestra** de la unión», no la unión en servicio.
  **Divergencia conocida con 2A.2, pendiente de reconciliar en la base:** `KB-LMD-012` se llama ahí «Ensayos
  mecánicos en HDPE». La traza sigue apuntando a ese `knowledge_id`; lo que cambia es el término publicado. No es
  una palabra suelta de MKT: ya salió en el **post #10 de noviembre 2026** («ensayos destructivos y no destructivos»,
  publicado) y el sitio la usa en `WEB-110`, `WEB-152` y `WEB-162` («Ensayos destructivos y no destructivos del
  hormigón»).
  **Lección de método, que me costó dos vueltas:** antes de plantear una disyuntiva «2A.2 vs. corrección de MKT»,
  revisar **primero** si el término ya está en los meses archivados y en `web_services.json`. Presenté el término
  como invención de MKT sin haber hecho ese barrido, y la pregunta quedó mal formulada. Una edición de MKT sí puede
  traer dos cosas mezcladas —una corrección factual y un término— y se separan; pero «no está en 2A.2» no equivale a
  «no es el término de IDIEM»: hay que mirar lo publicado y el sitio antes de concluir.
- **2026-12-22 (ronda 7 de enero 2027)** — llegaron los ajustes de Marcelo Olivares para **#4 y #9**; **#12 sigue en
  espera**.
- **#4 — un título corregido tiene que caber.** MKT: «"Las quebradas no responden igual" suena ambiguo, "¿igual que
  qué?"». Tenían razón. Pero su redacción (**«No todas las quebradas responden igual»**) se parte en **3 líneas** en
  la Plantilla 02 y la tercera tapa el kicker: `.c2ptitle` está anclado abajo (`bottom:7cqw`) y el kicker vive en
  `bottom:26cqw`, así que **la portada admite 2 líneas de ~16 caracteres y no más**. Como la plantilla no se varía
  por post, quedó «**Cada quebrada responde distinto**», que resuelve la ambigüedad, y se dejó `VERIFY` para que MKT
  confirme. Método: **antes de dar por aplicada una corrección de título, renderizar y mirar**; y al proponer
  alternativas, probarlas en el render, no estimarlas. El copy ya decía «no todas las quebradas responden igual» y
  no se tocó: la nota apuntaba a la portada, no al texto.
- **#9 — la corrección factual era real y el texto propuesto abre una traza que no existe.** MKT señaló que «La
  respuesta no se obtiene perforando para ver qué pasa» era engañosa: **la perforación del pozo sí es la etapa final
  de verificación** de disponibilidad. Correcto, y la frase salió. Su reemplazo se tomó **literal**. Pero nombra
  **«prospecciones geofísicas»** y **«modelación conceptual y numérica»**, y ninguna de las dos aparece en 2A.2, en
  `SRC-007` (servicios literales: caracterización de recursos hídricos en gabinete y terreno, estudios
  hidrogeológicos para disponibilidad, modelación hidrológica/hidrogeológica/de recursos hídricos) ni en
  `web_services.json` — «geofísic*» no aparece **en ninguna parte del repo**. El post ya traía el flag «no ampliar
  el alcance más allá del texto literal de SRC-007#C01», así que queda **bloqueado** hasta que MKT valide esas
  capacidades; si las confirman, se registran como fuente nueva (`SRC-010`).
  Regla que deja: **una corrección factual de MKT se aplica aunque traiga términos sin traza, pero el post no se
  publica mientras esos términos no estén validados.** Se aplica y se bloquea; no se edita el texto de MKT para
  esquivar el problema (lección de «destructivos», 18-12-2026) ni se publica sin respaldo.
- **2026-12-22 (ronda 7b)** — el usuario resolvió los dos puntos que quedaron abiertos en la ronda 7.
- **#9 desbloqueado: la fuente existía, fuera del repositorio.** «Prospecciones geofísicas» y «modelación
  conceptual y numérica» venían del **jefe de la División de Aguas**, así que son válidas. Quedaron registradas
  como **`SRC-010#C01`** (SAFE, con transcripción literal en `knowledge/expert_sources/`) y el post las cita como
  `auxiliary_id` junto a `SRC-007#C01`. **Bloquear estuvo bien: el error habría sido publicar sin traza o editar el
  texto de MKT.** El desenlace correcto de un bloqueo no es cambiar el copy, es **conseguir la fuente**. Cuando una
  capacidad sin traza viene de un especialista de IDIEM, el camino es preguntar de quién viene y registrarla, no
  descartarla.
- **#4: distinguir una indicación de corrección de un texto literal.** La nota de MKT («Supongo que la idea es "No
  todas las quebradas responde igual", corregir») era una **indicación**, no copy para publicar: el usuario pidió
  «la redacción correcta y necesaria para el post». Quedó «Cada quebrada responde distinto» sin `VERIFY`. Señal
  práctica: una nota que dice «supongo que la idea es…», «corregir» o que trae una errata de concordancia describe
  **el problema**, no el texto final; una nota que dice «yo reemplazaría la frase por "…"» entre comillas sí es
  texto literal (como la del #9). Ante la duda, preguntar.
