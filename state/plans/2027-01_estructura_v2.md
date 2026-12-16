# Enero 2027 — Estructura de contenidos (PROPUESTA v2, para revisión MKT)

**Estado:** PROPUESTA — no redactar copy hasta que MKT apruebe esta tabla.
**Total:** 16 posts (4 por semana; regla permanente desde enero 2027).
**Formatos:** 8 estáticos · 6 carruseles · 2 videos Remotion.
**Preflight:** ✔ limpio (`PYTHONPATH=src python -m idiem.preflight`) — las 4 ramas pendientes quedaron
fusionadas el 2026-12-01. La v1 se invalidó por haberse planificado sin ellas.
**Ventana de recencia leída:** dic-2026 (`state/plans/2026-12_*.json`, aprobado y programado salvo
Navidad y Año Nuevo) · nov-2026 + extras (aluviones, curso AICE, congreso hormigón, seminario NCh430)
· oct-2026 · sep-2026 (`content/archive/`).

## Decisiones MKT aplicadas (2026-12-01)

1. Diciembre se toma como cerrado para efectos de recencia (solo Navidad y Año Nuevo siguen abiertos).
2. **LMD se repite cambiando foco, tono y estilo** respecto de oct/nov, manteniendo su proporción (3 de 16).
3. **La línea de Aguas entra a la grilla mensual** (ya no como extras fuera de conteo).
4. Límites prorrateados a 16 posts: `max_posts_per_archetype` 2 → **3**, `max_posts_per_cta_type` 3 → **4**
   (`max_posts_per_hook_type` se mantiene en 3). `month_target_posts` 12 → **16** y
   `planner.default_target_count` 12 → **16**, `cadence_per_week` "2-3" → **"4"**. Aplicado en config.

## Distribución por célula

| Célula | Posts | Fundamento |
|---|---|---|
| INFRA OPERACIÓN MINERA | 5 | ítems frescos sin choque con dic (rehabilitación, obra civil, levantamiento en terreno, peritaje mecánico, hormigón I+D) |
| INFRA PÚBLICA RESILIENTE | 4 | 3 de la línea nueva de Aguas (SRC-007, validada MKT 28-10) + CES/LEED |
| INFRA HOSPITALARIA Y ASISTENCIAL | 4 | banco de temas sin usar; ⚠ bloqueo de fotos (ver abajo) |
| LAB MINERO DIGITAL | 3 | repetición con foco nuevo (decisión 2): HDPE, rocas, soldaduras |
| INFRA CRÍTICA TRANSPORTE | 0 | CONTENT_GAP |

## Tabla de asignación

| # | Fecha | Día | Cél. | Formato | Tema / ángulo | Evidencia | Arquetipo | hook | cta |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 04-01 | lun | IOM | Estático | La obra civil que no se ve: integridad de fundaciones, muros y túneles | KB-IOM-048, KB-IOM-051 | risk_prevention | scenario | knowledge |
| 2 | 05-01 | mar | IHA | Carrusel | Quién decide qué en una obra hospitalaria: mandante, proyectista y constructora | TOP-017 (SRC-005#C11) + cap. SRC-002#C10 (coordinación BIM/MEP) | problem_impact_capability | contrast | deep_dive |
| 3 | 07-01 | jue | LMD | Estático | Uniones HDPE: qué demuestra cada ensayo | KB-LMD-011, KB-LMD-012, KB-LMD-015 | technical_question | question | service_discovery |
| 4 | 08-01 | vie | IPR | Carrusel | Agua potable rural: antes de diseñar, diagnosticar lo físico, lo social y lo legal | TOP-030 (SRC-007#C03, #C01) + caso SRC-007#C04 (Araucanía, DGOP-DOH) | evidence_learning | process_step | technical_conversation |
| 5 | 11-01 | lun | IOM | Estático | Peritaje de fallas en elementos mecánicos | KB-IOM-010 | project_challenge | scenario | deep_dive |
| 6 | 12-01 | mar | LMD | **Video Remotion 9:16** | Soldaduras: qué se inspecciona y qué se califica | KB-LMD-016, KB-LMD-018, KB-LMD-019, KB-LMD-020 | capability_application | contrast | knowledge |
| 7 | 14-01 | jue | IHA | Estático | La sala de imagenología como ejemplo de complejidad hospitalaria | TOP-006 (SRC-002#C02, #C03) + cap. SRC-002#C10 (constructibilidad) | project_challenge | scenario | commercial_contact |
| 8 | 15-01 | vie | IOM | Carrusel | Ingeniería de rehabilitación: del levantamiento a la solución | KB-IOM-031, KB-IOM-034, KB-IOM-036, KB-IOM-037, KB-IOM-024, KB-IOM-032 | process_result | process_step | service_discovery |
| 9 | 18-01 | lun | IPR | Estático | ¿Cuánta agua subterránea hay realmente? Estudios hidrogeológicos y modelación | TOP-032 (SRC-007#C01) | technical_question | question | deep_dive |
| 10 | 19-01 | mar | IHA | Carrusel | Clínico, técnico, normativo o contractual: de dónde vienen los cambios en una obra hospitalaria | TOP-024 (SRC-002#C13, #C06) + KB-IHA-002 (diagnóstico contractual, Salud) | data_implication | insight | knowledge |
| 11 | 21-01 | jue | LMD | Estático | Ensayos de mecánica de rocas: los parámetros con que se diseña | KB-LMD-005 | capability_application | technical_claim | service_discovery |
| 12 | 22-01 | vie | IPR | **Video Remotion** (gráfico + mapa) | Planificar el agua por cuenca | TOP-033 (SRC-007#C01, #C05 Biobío/DGA, #C06 Magallanes/DGA) + cifras SRC-007#C16 | data_implication | data_point | technical_conversation |
| 13 | 25-01 | lun | IOM | Estático | Tecnología del hormigón (I+D) en infraestructura minera | KB-IOM-025 | problem_impact_capability | insight | deep_dive |
| 14 | 26-01 | mar | IPR | Carrusel | Certificación de sustentabilidad en edificación pública: CES y LEED | KB-IPR-009 | capability_application | technical_claim | service_discovery |
| 15 | 28-01 | jue | IHA | Estático | Cuando el diseño de licitación no conversa con la operación clínica | TOP-025 (SRC-002#C11, #C09) + cap. SRC-002#C10 (revisión del PMA) + KB-IHA-003 | risk_prevention | contrast | commercial_contact |
| 16 | 29-01 | vie | IOM | Carrusel | Levantamiento de información técnica en terreno: inspección visual, aérea y termográfica, escáner láser y dron | KB-IOM-044, KB-IOM-046 | process_result | insight | technical_conversation |

### Pain point y claim por post

| # | Pain point | Claim |
|---|---|---|
| 1 | la obra civil enterrada es la que menos se inspecciona y la que sostiene todo lo demás | gestión de vulnerabilidad e integridad estructural aplicada a fundaciones, muros y túneles |
| 2 | el reproceso aparece cuando una decisión cruza etapas sin responsable | hoja de ruta de mitigación por fases con coordinación BIM/MEP |
| 3 | se pide «el ensayo» sin saber qué queda demostrado con él | ensayos no destructivos y mecánicos que verifican el cumplimiento del proyecto en uniones HDPE |
| 4 | una solución de agua rural que falla porque se diseñó sin entender el sistema, la comunidad ni la situación legal | metodología de diagnóstico físico, social y legal previa al diseño, con ingeniería de detalle y perforación de pozos |
| 5 | un elemento mecánico falla y la faena se queda sin saber por qué | peritaje de fallas en elementos mecánicos |
| 6 | se asume que «cada soldadura quedó verificada» | inspección no destructiva por muestreo y calificación de procedimientos y soldadores |
| 7 | un solo recinto concentra blindaje, losas, climatización y gases, y se coordina tarde | análisis de constructibilidad y coordinación de especialidades |
| 8 | se interviene una estructura sin levantar su condición existente ni evaluar alternativas | levantamiento, diagnóstico, alternativas e ingeniería de rehabilitación con soporte de laboratorios |
| 9 | se perfora o se planifica sin saber cuánta agua subterránea hay | estudios hidrogeológicos y modelación para disponibilidad de agua subterránea |
| 10 | los cambios se ejecutan sin clasificar su origen y el reclamo queda como discusión retrospectiva | diagnóstico contractual y clasificación del origen de los cambios |
| 11 | se diseña sobre el macizo rocoso con parámetros supuestos | ensayos de mecánica de rocas sobre el material real |
| 12 | el agua se decide obra por obra cuando la unidad real es la cuenca | caracterización de recursos hídricos y modelación a escala de cuenca |
| 13 | el hormigón en faena enfrenta condiciones que el estándar no previó | investigación y desarrollo en tecnología del hormigón |
| 14 | la sustentabilidad se declara pero no se acredita | asesoría y evaluación para certificación CES y LEED |
| 15 | el diseño de licitación compromete plazo y precio antes de validar el Programa Médico Arquitectónico | revisión del PMA y análisis de prefactibilidad de un reclamo |
| 16 | el plano ya no representa lo construido y nadie levantó la condición real | inspección visual, aérea y termográfica, y modelos 3D con escáner láser y dron |

## Verificación de diversidad (calculada)

- Arquetipos: **8 distintos**, máximo 3 (`capability_application`) — tope nuevo = 3 ✔
- hook_type: 7 distintos, máximo 3 (`scenario`, `contrast`, `insight`) — tope 3 ✔
- cta_type: 5 distintos, máximo 4 (`deep_dive`, `service_discovery`) — tope nuevo = 4 ✔
- `commercial_contact`: **2/16 (12 %)**, no es default ✔
- Sin repetición consecutiva de arquetipo, hook, cta, célula ni formato ✔
- Estáticos nunca en días consecutivos; carruseles y videos siempre separados ✔

## LMD: qué cambia respecto de oct/nov (decisión 2)

| # | Pieza anterior | Enero cambia a |
|---|---|---|
| 3 | nov #10 HDPE «de la fabricación al montaje» (carrusel · process_result · process_step · service_discovery) | **estático**, foco en *qué demuestra cada ensayo* (END vs mecánicos) en vez de las etapas; `technical_question` · `question` |
| 6 | sep #12 END soldaduras, foco en calificación (KB-LMD-020) | **video vertical 9:16**, foco en las *capas de inspección* (visual/superficial → defectos internos) y recién al final la calificación; `capability_application` · `contrast` |
| 11 | oct #3 geotecnia y rocas fue el **saludo del Día del Geólogo** (institucional), no un post técnico | **post técnico** sobre los parámetros de diseño del macizo rocoso; `capability_application` · `technical_claim` |

## Videos Remotion

Ambos caen en los usos que la skill `video-carrusel-idiem` no cubre (`docs/14_PLAYBOOK_PRODUCCION.md`):

- **#6 Soldaduras — vertical 9:16.** Formato que la skill no produce. Capas sucesivas de inspección y, al
  cierre, qué se califica. Regla de memoria respetada: la soldadura se **inspecciona por muestreo**, se
  **califica al soldador y al procedimiento**.
- **#12 Agua por cuenca — gráfico animado con mapa.** «Mapa de proyectos» es uso declarado de Remotion.
  Nombra Biobío (DGA) y Magallanes y Antártica Chilena (DGA), autorizados por MKT (SRC-007#C05/#C06), y
  puede usar las cifras institucionales vigentes (SRC-007#C16: 800+ profesionales, 450.000 ensayos/año,
  540 estudios/año) como `data_point`.

Condiciones: **primer video de cada formato nuevo requiere aprobación MKT** antes de repetirlo; hay que
adjuntar `jequinones87/motion-graphics-ia` a la sesión; rigen las mismas reglas de marca (textos literales
aprobados, Montserrat incrustada, logo vectorial, movimiento sobrio, render cuadro a cuadro, QA visual).
Diciembre #4 ya es un video gráfico Remotion (`idiem-controversias`): **variar la gramática visual**
para que no se sientan la misma pieza.

## ⛔ Bloqueo de producción: fotos de salud

Para los 4 posts IHA quedan **2 fotos genéricas** (`PHO-0058`, `PHO-0085`). Están en cooldown de 3 meses:
`PHO-0067` (nov), `PHO-0082`, `PHO-0053`, `PHO-0083`, la foto MKT de edificio de salud y `hospital_chiloe`
(todas dic). La librería solo tiene 5 fotos marcadas IHA y 3 son genéricas.

- **Opción A (preferida):** MKT entrega **4 fotos de infraestructura hospitalaria** del Drive (≤ 5 MB,
  idealmente ~2 MB) y se registran en `config/photo_library/photo_manifest.csv`.
- **Opción B:** IHA baja a 2 posts y los otros 2 pasan a IOM (hay material fresco) o a Aguas (TOP-037).

No bloquea la revisión de esta estructura, sí la producción de las piezas.

## VERIFY abiertos (cerrar antes de programar — checklist E.15)

| # | VERIFY | Quién cierra |
|---|---|---|
| 1 | KB-IOM-048/051 son `USE_AUDITED_CORRECTION`: el alcance va a alto nivel, sin detallar ensayos | especialista IOM |
| 4 | Nombrar el convenio DGOP-DOH / Programa Infraestructura para el Buen Vivir y la Región de la Araucanía (autorizado MKT 28-10; reconfirmar sensibilidad del caso) | MKT |
| 5 | KB-IOM-010 `USE_AUDITED_CORRECTION`; **un post, un tema**: solo elementos mecánicos, sin mezclar inspección de acero (aprendizaje MKT 02-11) | especialista IOM |
| 12 | Vigencia de las cifras institucionales SRC-007#C16 al momento de publicar | MKT |
| 13 | KB-IOM-025 `USE_AUDITED_CORRECTION`: I+D en hormigón a alto nivel, sin resultados ni superlativos; cambiar foco respecto de oct #11 | especialista IOM |
| 14 | Rol vigente de IDIEM en CES y LEED. **Green Hospital no se menciona** (certificación propia IDIEM, pertenece a salud) | MKT |
| 15 | KB-IHA-003 `USE_AUDITED_CORRECTION`: prefactibilidad de reclamo a alto nivel | MKT |
| 6, 12 | Primer video de cada formato nuevo: aprobación MKT antes de repetirlo | MKT |

## Riesgos registrados (no bloquean, se vigilan al redactar)

- **#2, #7, #15** apoyan su capacidad IDIEM en `SRC-002#C10` (la misma hoja de ruta en 3 fases, ya usada en
  dic #5). Cada post nombra **una componente distinta** (coordinación BIM/MEP · constructibilidad ·
  revisión del PMA) y no repite la formulación.
- **#8 vs oct #12:** oct usó KB-IOM-030 (revisión de un proyecto de rehabilitación). Enero toma el ciclo de
  ingeniería de rehabilitación; son ítems distintos y hay 3 meses, pero el foco debe quedar claramente
  separado.
- **#16 vs nov #7:** nov fue modelamiento digital de estructuras (KB-IOM-012). Enero es *cómo se levanta* la
  información en terreno (dron, termografía, escáner), no el modelo.
- **#11 vs dic #13:** dic usó KB-LMD-021 (laboratorio de geotecnia) para el Día del Suelo, con foco en
  suelos y relaves. Enero es **rocas**, no suelos.
- **#1 vs nov #3 y dic #3:** mismo programa de gestión de vulnerabilidad, otro tipo de activo (nov: torres
  de transmisión; dic: equipos estáticos; enero: obra civil). No repetir la formulación del programa.
- **Aluviones** (TOP-031, TOP-035 a TOP-037) queda **fuera** de enero: los extras de noviembre ya lo cubren
  y siguen en revisión MKT.
- **Enero es temporada de vacaciones en Chile.** Si MKT prefiere, la semana 1 puede ir más liviana y los
  posts densos (carruseles y videos) moverse a las semanas 3 y 4.

## Sin efemérides en enero

`config/efemerides.json` no registra fechas en enero. Si MKT quiere una pieza conmemorativa, iría con
arquetipo `institutional_or_occasion`, **fuera de los límites**, y el mes quedaría en 17 piezas.
