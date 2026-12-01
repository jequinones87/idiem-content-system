# Enero 2027 — Estructura de contenidos (PROPUESTA v1, para revisión MKT)

> ⛔ **INVALIDADA (2026-12-01).** Esta v1 se armó sin ver el trabajo de 4 ramas sin fusionar
> (diciembre 2026, extras de noviembre, playbook de producción y la línea nueva de Aguas).
> Tras fusionarlas, 12 de los 16 posts chocan con diciembre o están bloqueados. **No usar.**
> Se reemplaza por la v2. Detalle del choque al final del archivo.

**Estado:** INVALIDADA — reemplazada por la v2.
**Total:** 16 posts (4 por semana; nueva cadencia permanente desde enero 2027).
**Formatos:** 8 estáticos · 6 carruseles · 2 videos Remotion.
**Comparado contra:** `content/archive/2026-10.json` y `2026-11.json`.
**⚠ Falta diciembre 2026:** no existe en `content/archive/` ni en `state/plans/`. La ventana de
recencia de enero debería ser dic+nov; hoy se verificó contra oct+nov.

## Distribución por célula

| Célula | Posts | Fundamento |
|---|---|---|
| INFRA OPERACIÓN MINERA | 6 | 53 ítems frescos (`content_coverage` = OK) + 6 temas IOM del banco |
| INFRA PÚBLICA RESILIENTE | 4 | 17 ítems frescos (OK) |
| LAB MINERO DIGITAL | 3 | 18 ítems frescos, pero HDPE (nov #10) y Triaxial (oct #6) quedan fuera por recencia → solo 3 subtemas distintos disponibles |
| INFRA HOSPITALARIA Y ASISTENCIAL | 3 | 2A.2 casi agotado (solo contractual + Green Hospital NAME_ONLY); se repone con el banco de temas (TOP-*) y la capacidad validada SRC-004#C03 |
| INFRA CRÍTICA TRANSPORTE | 0 | CONTENT_GAP (sin conocimiento técnico activo) |

## Tabla de asignación (antes de redactar)

| # | Fecha | Día | Célula | Formato | Tema / ángulo | Evidencia | Arquetipo | hook_type | cta_type | Pain point | Claim |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 04-01 | lun | IOM | Estático | ¿Quién define qué es crítico? La criticidad como punto de partida del análisis de riesgo | KB-IOM-026 + aux SRC-006#C05, SRC-001#C03 | technical_question | question | knowledge | se analiza el riesgo sin un criterio claro de qué es crítico | definir criticidad e interrelaciones es el punto de partida del análisis de riesgo |
| 2 | 05-01 | mar | IPR | Carrusel | Soporte técnico ante el Panel Técnico de Concesiones | KB-IPR-006 + KB-IPR-007 | problem_impact_capability | contrast | service_discovery | una controversia de concesión se discute sin sustento técnico independiente | peritaje de controversias contractuales y soporte técnico ante el Panel Técnico de Concesiones |
| 3 | 07-01 | jue | LMD | Estático | Ensayos de mecánica de rocas para la industria minera | KB-LMD-005 | capability_application | technical_claim | deep_dive | se diseña sobre el macizo rocoso con parámetros supuestos | ensayos de mecánica de rocas sobre el material real |
| 4 | 08-01 | vie | IHA | Carrusel | ¿Seguirá operativo después del terremoto? Elementos no estructurales en hospitales | TOP-001 (SRC-004#C04, #C06) + capacidad SRC-004#C03 | risk_prevention | question | technical_conversation | la estructura resiste, pero cielos, ductos y equipos dejan el hospital fuera de servicio | diagnóstico estructural hospitalario: conservación, daños, análisis sísmico y estático |
| 5 | 11-01 | lun | IOM | Estático | Tres niveles de análisis de riesgo de incendio (y por qué el checklist no basta) | TOP-018 (SRC-001#C04, #C05) + KB-IOM-026 | data_implication | contrast | deep_dive | el checklist normativo se confunde con un análisis de riesgo | tres niveles de análisis: simple, medio y avanzado con consecuencias operacionales |
| 6 | 12-01 | mar | IPR | Carrusel | Certificación de sustentabilidad en edificación pública: CES y LEED | KB-IPR-009 | capability_application | insight | service_discovery | la sustentabilidad se declara pero no se acredita | asesoría y evaluación para certificación CES / LEED en el sector público |
| 7 | 14-01 | jue | IOM | **Video Remotion** (gráfico animado) | La curva P-F: detectar el deterioro antes de la falla | TOP-020 (SRC-003#C09, SRC-006#C01/#C04, SRC-001#C10) + KB-IOM-057, KB-IOM-055 | process_result | scenario | knowledge | la falla se atiende cuando ya detuvo la operación | análisis predictivo de fallas y sensorización con datos en tiempo real |
| 8 | 15-01 | vie | LMD | Estático | Laboratorio en obra: seguimiento digital de los resultados de ensayo | KB-LMD-002 + KB-LMD-003 | problem_impact_capability | insight | deep_dive | los resultados de ensayo llegan tarde para decidir en obra | seguimiento en línea de resultados de ensayo del laboratorio en faena |
| 9 | 18-01 | lun | IOM | Carrusel | Ingeniería de rehabilitación: del levantamiento a la solución | KB-IOM-031, KB-IOM-034, KB-IOM-036, KB-IOM-024, KB-IOM-032 | project_challenge | process_step | service_discovery | se rehabilita sin levantar la condición existente ni evaluar alternativas | levantamiento, diagnóstico, alternativas e ingeniería de rehabilitación con soporte de laboratorios |
| 10 | 19-01 | mar | IHA | Estático | Hospitales que envejecen: cómo se acumula la vulnerabilidad estructural | TOP-003 (SRC-004#C01, #C02) + capacidad SRC-004#C03 | data_implication | insight | knowledge | la vulnerabilidad se acumula sin que nadie la mida | diagnóstico estructural del estado de conservación y análisis sísmico |
| 11 | 21-01 | jue | IPR | Carrusel | Evaluación estructural de un puente existente — Puente Viejo Cautín | KB-IPR-022 | evidence_learning | scenario | commercial_contact | un puente en servicio sin evaluación estructural actualizada | evaluación estructural y peritaje de un puente existente |
| 12 | 22-01 | vie | IOM | Estático | Análisis de vibraciones en equipo rotativo | KB-IOM-056 | risk_prevention | technical_claim | technical_conversation | el equipo rotativo avisa antes de fallar y nadie lo escucha | análisis de vibraciones de equipo rotativo |
| 13 | 25-01 | lun | LMD | **Video Remotion** (vertical 9:16) | Soldaduras: qué se inspecciona y qué se califica | KB-LMD-016, KB-LMD-018, KB-LMD-019, KB-LMD-020 | technical_question | question | deep_dive | se asume que "cada soldadura está verificada" | inspección no destructiva por muestreo (visual/superficial y defectos internos) y calificación de procedimientos y soldadores |
| 14 | 26-01 | mar | IHA | Estático | Salas eléctricas de un hospital: polvo, calor y arcos que no se ven | TOP-028 (SRC-003#C14, SRC-005#C03) | risk_prevention | risk | commercial_contact | el riesgo eléctrico del hospital está fuera de la vista y del mantenimiento | riesgos de incendio en salas eléctricas y su impacto en la infraestructura física |
| 15 | 28-01 | jue | IOM | Carrusel | Estudio de impacto acústico y mapas de ruido en proyectos mineros | KB-IOM-005, KB-IOM-064, KB-IOM-022, KB-IOM-029 | project_challenge | contrast | technical_conversation | el ruido del proyecto se estima sin modelo de propagación | estudio de impacto acústico, modelo de propagación y mapas de ruido |
| 16 | 29-01 | vie | IPR | Estático | Ingeniería contractual en obra pública: análisis a la programación de la obra | KB-IPR-013 | process_result | process_step | commercial_contact | el atraso se discute sin un análisis de la programación | análisis a la programación de la obra en contratos públicos |

## Verificación de diversidad (calculada, no estimada)

- Arquetipos: 8 distintos — risk_prevention 3; technical_question, problem_impact_capability,
  capability_application, data_implication, process_result, project_challenge 2 cada uno;
  evidence_learning 1.
- hook_type: 7 distintos, máximo 3 (question, contrast, insight).
- cta_type: 5 distintos — deep_dive 4; knowledge, service_discovery, technical_conversation,
  commercial_contact 3 cada uno. `commercial_contact` = 3/16 (19 %), no es default.
- Sin repetición consecutiva de arquetipo, hook_type, cta_type, célula ni formato.

### Ajuste de límites que requiere aprobación MKT

`config/editorial_diversity.json → limits_per_month` está calibrado para 12 posts. Con 16 es
aritméticamente infactible sin ajustar:

- `max_posts_per_cta_type: 3` → **4**. Hay 7 cta_type, pero `event` exige un evento/webinar y
  `download` un recurso descargable; sin ellos quedan 5 tipos × 3 = 15 < 16.
- `max_posts_per_archetype: 2` → **3**. Son 8 arquetipos (2 × 8 = 16 exacto, sin holgura) y
  `evidence_learning` exige relación textual proyecto/caso, con la regla de **un solo caso
  nombrado por mes** → tope real de 1. Quedan 15 cupos para 7 arquetipos.
- `max_posts_per_hook_type` se mantiene en **3** (no hace falta subirlo).
- `month_target_posts: 12` → **16** (y `planner.json → default_target_count`).

## VERIFY abiertos (cerrar antes de programar — checklist E.15)

| # | VERIFY | Quién cierra |
|---|---|---|
| 1 | Vigencia y aplicabilidad de la NCC 40 como referencia de criticidad | especialista IOM |
| 2 | Alcance exacto del rol de IDIEM ante el Panel Técnico de Concesiones (soporte técnico, no asesoría legal) | MKT + especialista IPR |
| 6 | Rol vigente de IDIEM en CES y LEED. **Green Hospital no se menciona acá** (es certificación propia IDIEM, pertenece a salud) | MKT |
| 11 | Sensibilidad del caso **Puente Viejo Cautín** (proyecto nombrado) — validar **antes** de redactar | MKT |
| 14 | Vigencia del RIC / DS N°8 citado en SRC-005#C03 | MKT + especialista |
| 15 | Norma acústica aplicable a proyectos mineros (D.S. 38/2011 MMA y su reemplazo D.D. 14/24) | especialista acústica |
| 7, 13 | **Primer video de cada formato nuevo** requiere aprobación MKT antes de repetirlo | MKT |

## Videos Remotion — por qué Remotion y no la skill de carrusel

Regla de CLAUDE.md: la skill `video-carrusel-idiem` manda cuando se anima un carrusel/post aprobado
1080×1080. Los dos videos propuestos están en los usos que esa skill no cubre:

- **#7 Curva P-F** — gráfico animado (la curva se dibuja: P → ventana de detección → F). No hay
  cifras de IDIEM: todo es conceptual (SAFE), sin datos de proyectos.
- **#13 Soldaduras** — formato **vertical 9:16**, que la skill no produce. Secuencia por capas:
  inspección visual/superficial → detección de defectos internos → calificación de procedimiento y
  soldador. Respeta la regla de memoria: la soldadura se **inspecciona por muestreo**, se **califica
  al soldador y al procedimiento**.

Rigen las mismas reglas que la skill: textos literales aprobados, Montserrat incrustada, logo
vectorial oficial, movimiento sobrio, sin IA generativa de video, render cuadro a cuadro y QA visual.
Para producirlos hay que adjuntar el repo `jequinones87/motion-graphics-ia` (no está en esta sesión).

## Bloqueos de insumos

1. **Fotos de salud (IHA).** La librería tiene 5 fotos marcadas IHA y 3 son genéricas;
   `PHO-0067` (generica_hospital) se usó en noviembre y queda en cooldown hasta febrero. Para 3 posts
   IHA se necesitan **3–5 fotos nuevas de infraestructura hospitalaria** desde el Drive de IDIEM
   (≤ 5 MB, idealmente ~2 MB). `PHO-0082` nombra un hospital (Queilén) → requiere validación de
   sensibilidad si se usa.
2. **Diciembre 2026** no está en el repo (ver arriba).

## Decisiones pendientes para MKT

1. Cadencia lun / mar / jue / vie — confirmar (enero es temporada de vacaciones en Chile).
2. Efemérides: `config/efemerides.json` no tiene ninguna fecha en enero. ¿Se agrega alguna pieza
   conmemorativa? Si se agrega, va con arquetipo `institutional_or_occasion` y **no** cuenta para los
   límites, quedando el mes en 17 piezas.
3. ¿Hay webinar o evento en enero? Habilitaría `cta_type: event` y cambiaría la grilla.
4. Mezcla de células IOM 6 / IPR 4 / LMD 3 / IHA 3.
5. Ajuste de límites de diversidad (sección arriba).


---

## ⛔ Por qué esta v1 quedó invalidada (2026-12-01)

No se corrió `PYTHONPATH=src python -m idiem.preflight` (paso 0 obligatorio de
`docs/14_PLAYBOOK_PRODUCCION.md`), así que se planificó sin ver 4 ramas con trabajo no integrado:
`charming-newton-hvt1kx` (diciembre + extras de noviembre + playbook + registro + preflight),
`loving-brahmagupta-xryptv` (rondas MKT de Navidad/Año Nuevo), `sleepy-fermi-1jpnl9` (pendón
aluviones). Ya están fusionadas en `claude/gallant-lamport-tb211r` y el preflight queda limpio.

Choque con diciembre 2026 (`state/plans/2026-12_asignacion.json`):

| # v1 | Tema | Estado | Motivo |
|---|---|---|---|
| 1 | Criticidad / análisis de riesgo | riesgo alto | misma familia SRC-001 que dic #2, a 1 mes |
| 2 | Panel Técnico de Concesiones | choque | dic #4 usó KB-IPR-006 (video Remotion); KB-IPR-007 estaba en respaldo con vigencia por verificar |
| 3 | Mecánica de rocas | riesgo alto | geotecnia/rocas en oct #3, oct #6 y dic #13 |
| 4 | Elementos no estructurales (TOP-001) | choque | dic #1 |
| 5 | Tres niveles de riesgo de incendio (TOP-018) | choque | dic #2 |
| 6 | CES / LEED (KB-IPR-009) | sobrevive | nunca usado |
| 7 | Curva P-F (TOP-020, video Remotion) | choque | dic #8; además dic #4 ya es video gráfico Remotion |
| 8 | Laboratorio en obra digital (KB-LMD-002/003) | riesgo alto | subtema en nov #2 (2 meses) y sep #4 |
| 9 | Ingeniería de rehabilitación | sobrevive | nunca usado |
| 10 | Hospitales que envejecen (TOP-003) | choque | dic #12 |
| 11 | Puente Viejo Cautín | bloqueado | diciembre lo removió: evidencia 2A.2 mínima, EXPERT_INPUT_REQUIRED |
| 12 | Vibraciones de equipo rotativo (KB-IOM-056) | riesgo alto | dic #8 (KB-IOM-023 incluye vibraciones) y sep #10 mismo kid |
| 13 | END soldaduras | sobrevive con aviso | KB-LMD-020 se usó en sep #12 (4 meses); KB-LMD-016/018/019 sin usar |
| 14 | Salas eléctricas de hospital (TOP-028) | riesgo alto | dic #7 es eléctrico hospitalario (RIC) |
| 15 | Acústica minera | choque | dic #6 usó KB-IOM-064 (+ KB-IOM-005, KB-IOM-022) |
| 16 | Contractual obra pública (KB-IPR-013) | riesgo | dic #4 fue controversias contractuales, a 1 mes |

Material que la v1 no contemplaba y que sí sirve para enero:

- **Línea nueva de Aguas (IPR)**, fuentes SRC-007/008/009 validadas por MKT: TOP-030 (agua potable
  rural), TOP-032 (hidrogeología y modelación), TOP-033 (planificación por cuenca), TOP-037
  (quebradas propensas). TOP-031/035/036 ya se usaron en los extras de aluviones de noviembre.
- Banco IHA sin usar: TOP-004, 005, 006, 008, 010, 011, 013, 014, 017, 023, 024, 025, 026, 027.
  Los marcados «cercano a nov #4» quedan admisibles en enero (se cumplen los 2 meses).
- Regla de marca permanente (MKT 16-11-2026): **IDIEM no es empresa de ingeniería, sino de ensayos,
  laboratorios de estructuras y materiales; IDIEM no construye.** Excepción (17-11): los nombres de
  servicio de 2A.2 que contienen «ingeniería» se mantienen.
- `docs/14_PLAYBOOK_PRODUCCION.md` + `config/production_registry.json` + `idiem.preflight`: métodos
  vigentes por formato y paso 0 obligatorio antes de producir.
