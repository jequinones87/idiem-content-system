# 14 — Temas vetados para contenido público

> Fuente ejecutable: **`config/blocked_topics.json`** · Código: `src/idiem/blocked_topics.py`
> · Tests: `tests/test_blocked_topics.py`

Un **tema vetado** es un tema que MKT decidió que no sale en redes, aunque exista
evidencia impecable en 2A.2. No es un problema de trazabilidad: es una decisión
comercial y editorial que **manda sobre toda la jerarquía de fuentes**.

```
TEMA VETADO  >  reglas de células  >  reglas editoriales  >  servicios/brochures
             >  Sales Intelligence  >  casos  >  fuentes externas
```

Que un `knowledge_id` sea válido, trazable y esté permitido por su `generation_policy`
**no lo habilita** si su tema está vetado.

## Qué bloquea y dónde

| Capa | Efecto |
|---|---|
| `planner._candidates` | los `blocked_knowledge_ids` no entran a la grilla del mes |
| `retrieval.RetrievalEngine.retrieve` | no se devuelven como evidencia |
| `drafting.assert_no_blocked_topic` | el copy publicable falla (`ValueError`) |
| `graphic.build_graphic_brief` | el texto de la pieza falla (`ValueError`) |
| `editorial_qa.check_piece` | hallazgo `FAIL blocked_topic` / `FAIL blocked_topic_knowledge_id` |

La detección ignora mayúsculas y acentos (`INSPECCION TECNICA` = `Inspección técnica`) y
usa límites de palabra, para que `ITO` no haga match dentro de *auditoría*, *éxito* o
*circuito*.

## Revisar un texto a mano

```bash
PYTHONPATH=src python3 -m idiem.blocked_topics "texto del post"
cat copy.txt | PYTHONPATH=src python3 -m idiem.blocked_topics
```

Sale `0` si el texto es publicable y `1` si toca un tema vetado, nombrando el término.

## Veto vigente

### BLK-001 — ITO / Inspección técnica de obra / Asesoría a la Inspección Fiscal

**Decidido por MKT el 2026-12-16. Estado: BLOCKED.**

**Regla:** nada que diga **ITO**, en ninguna de sus formas ni nombres, sale en contenido
público de IDIEM. No se planifica, no se redacta, no se grafica, no se programa y no se
publica — **tampoco como mención de paso dentro de un post de otro servicio**.

**Términos vetados en copy y en texto de la pieza:** `ITO`, `inspección técnica`,
`inspección técnica de obra(s)`, `inspección técnica de especialidades`,
`inspección técnica de estudio`, `inspección de obra(s)`, `inspector técnico de obra`,
`inspección fiscal`, `asesoría a la inspección técnica`, `asesoría a la inspección fiscal`,
`supervisión de obra(s)`, y los hashtags `#ITO`, `#InspecciónTécnica`, `#InspecciónTécnicaDeObra`,
`#InspecciónDeObra`.

**Fuentes bloqueadas:**

- 2A.2: `KB-IPR-001` (Asesoría a Inspección Fiscal · SGC ISO 9001:2015 para informes de
  inspección técnica).
- Sitio web: `WEB-005`, `WEB-014`, `WEB-023`, `WEB-030`, `WEB-085`, `WEB-086`, `WEB-137`,
  `WEB-138`, `WEB-140`, `WEB-141` (rama completa de Inspección técnica de obra /
  Inspección de obra).
- Ofertas sueltas dentro de servicios que **no** están vetados: `ITO – BIM` (WEB-053),
  `Asesoría a la inspección fiscal` y variantes (WEB-085/137),
  `Inspección técnica de elementos industrializados en fábrica` (WEB-091/144).

**Lo que NO queda vetado** (la palabra *inspección* sola no está prohibida):

- Ensayos, END y control de calidad de materiales.
- `KB-IOM-027` Inspección de estructuras de acero y peritajes de falla.
- Inspección de plantas de hormigón y evaluación de conformidad.
- Servicios cuyo id no está bloqueado aunque su ficha mencione inspección técnica de
  paso (BIM, estudios de industrialización, peritajes): lo vetado es **nombrar el
  servicio ITO y usar sus términos en el copy**.

**Ejemplo entregado por MKT** de lo que no debe detallarse en redes: el post
`PLAN-KB-IPR-001-08` de noviembre 2026 ("Calidad en los informes · Asesoría a Inspección
Fiscal · ISO 9001:2015"). Quedó marcado `BLOCKED_TOPIC` / `do_not_publish` en
`content/archive/2026-11.json` y en `state/plans/2026-11_*.json`; el texto se conserva
**solo como evidencia de auditoría**, nunca como referencia editorial.

> ⚠️ **Ese post alcanzó a publicarse en LinkedIn el 2026-11-20** (confirmado por MKT el
> 2026-12-16). **Estas reglas impiden crear contenido nuevo con el tema vetado; no retiran
> lo ya publicado.** El takedown es manual y lo hace MKT. Mientras no se confirme, el
> archivo mensual lleva `takedown_status: "PENDIENTE"`; al retirarlo se cambia a
> `"RETIRADO"` con la fecha.

### Qué hacer cuando un veto alcanza a contenido ya publicado

1. Marcar la pieza en `content/archive/AAAA-MM.json` y en `state/plans/`:
   `takedown_required: true`, `takedown_status: "PENDIENTE"`, `published_on`.
2. Avisar a MKT para que lo baje de LinkedIn; el repo no puede hacerlo.
3. Al confirmar, pasar `takedown_status` a `"RETIRADO"` con la fecha.
4. Revisar si el mismo tema quedó en piezas anteriores:
   `PYTHONPATH=src python3 -m idiem.editorial_qa --month AAAA-MM` sobre los meses archivados.

**Pendiente de confirmación con MKT:**

1. `WEB-086` / `WEB-138` *Certificación de proyectos habitacionales*: bloqueados por
   colgar de la rama de Inspección de obra y por declarar inspección técnica en terreno.
   ¿Se desbloquea como servicio propio, redactado sin términos ITO?
2. ¿El veto cubre solo el servicio ITO, o también toda mención de "inspección técnica"
   dentro de piezas de otros servicios? **Hoy bloquea ambos (fail closed).**

## Cómo agregar o levantar un veto

1. Editar `config/blocked_topics.json` (no se toca código ni `data/`).
2. Registrar `decided_on`, `decided_by` y `reason`: un veto sin motivo escrito no es auditable.
3. Correr `python3 -m pytest tests/test_blocked_topics.py`.
4. Revisar los meses ya armados: `PYTHONPATH=src python3 -m idiem.editorial_qa --month AAAA-MM`
   marca con `FAIL blocked_topic` cualquier pieza que haya quedado dentro del nuevo veto.
5. Anotar la decisión en `docs/09_EDITORIAL_MEMORY.md`.

Para **levantar** un veto hace falta decisión explícita de MKT por escrito. Ante duda,
se mantiene bloqueado (fail closed).
