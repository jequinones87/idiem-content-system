"""Temas vetados por MKT — barrera transversal y fail-closed.

Veto vigente: BLK-001 (ITO / inspección técnica de obra / inspección de obra /
asesoría a la Inspección Fiscal). Decisión MKT 2026-12-16.
"""

import json

import pytest

from idiem.blocked_topics import load_blocked_topics
from idiem.drafting import assert_no_blocked_topic
from idiem.editorial_qa import check_piece
from idiem.loader import CONFIG_DIR
from idiem.planner import MonthlyPlanner
from idiem.retrieval import RetrievalEngine, RetrievalQuery

ITO_COPY = (
    "En #IDIEM asesoramos a la Inspección Fiscal en la inspección técnica y la "
    "supervisión de obras y equipamiento, con un sistema de gestión de calidad "
    "certificado ISO 9001:2015."
)


@pytest.fixture(scope="module")
def bt():
    return load_blocked_topics()


# --- configuración -----------------------------------------------------------
def test_config_file_exists_and_declares_ito():
    data = json.loads((CONFIG_DIR / "blocked_topics.json").read_text(encoding="utf-8"))
    ids = {t["id"] for t in data["topics"]}
    assert "BLK-001" in ids
    blk = next(t for t in data["topics"] if t["id"] == "BLK-001")
    assert blk["status"] == "BLOCKED"
    assert blk["reason"].strip()
    assert "KB-IPR-001" in blk["blocked_knowledge_ids"]


def test_rules_are_external_not_hardcoded(tmp_path):
    """La capa es configurable: sin archivo no bloquea, con archivo bloquea."""
    empty = load_blocked_topics(tmp_path / "no_such_file.json")
    assert empty.violations(ITO_COPY) == []
    assert empty.blocked_knowledge_ids == frozenset()

    custom = tmp_path / "blocked.json"
    custom.write_text(json.dumps({
        "topics": [{"id": "BLK-TEST", "label": "Tema de prueba", "status": "BLOCKED",
                    "reason": "prueba", "copy_terms": ["tema prohibido"],
                    "blocked_knowledge_ids": ["KB-TEST-001"]}]
    }), encoding="utf-8")
    reg = load_blocked_topics(custom)
    assert [v.term for v in reg.violations("habla del tema prohibido")] == ["tema prohibido"]
    assert reg.is_blocked_knowledge_id("KB-TEST-001")


# --- detección de términos ----------------------------------------------------
def test_blocks_the_example_post_copy(bt):
    terms = {v.term for v in bt.violations(ITO_COPY)}
    assert "inspección técnica" in terms
    assert "inspección fiscal" in terms
    assert "supervisión de obras" in terms


@pytest.mark.parametrize("text", [
    "Realizamos ITO en obras de edificación.",
    "Servicio de inspección técnica de obra para el mandante.",
    "Asesoría a la inspección técnica de especialidades.",
    "#ITO #Construcción",
    "#InspecciónTécnica",
    "INSPECCION TECNICA DE OBRAS",  # sin acentos y en mayúsculas
])
def test_blocked_variants(bt, text):
    assert bt.violations(text), f"debería bloquear: {text}"


@pytest.mark.parametrize("text", [
    "La auditoría de cierre de la biblioteca 2A.2.",
    "El circuito tuvo éxito y mérito técnico.",
    "Ensayos de laboratorio y END de soldaduras por muestreo.",
    "Inspección de estructuras de acero y peritajes de falla.",
    "Inspección de plantas de hormigón y evaluación de conformidad.",
    "Monitoreo e instrumentación de depósitos de relaves.",
])
def test_allowed_adjacent_not_blocked(bt, text):
    assert bt.violations(text) == [], f"no debería bloquear: {text}"


# --- barreras del pipeline ----------------------------------------------------
def test_drafting_fails_closed_on_blocked_copy():
    draft = {"hook": "Un informe de inspección técnica sin proceso controlado.",
             "body": "", "cta": ""}
    with pytest.raises(ValueError, match="Tema vetado"):
        assert_no_blocked_topic(draft)


def test_drafting_allows_clean_copy():
    assert_no_blocked_topic({"hook": "Ensayos de hormigón en obra.", "body": "", "cta": ""})


def test_retrieval_does_not_return_blocked_knowledge_id(kb):
    hits = RetrievalEngine(kb).retrieve(RetrievalQuery(cell="INFRA PÚBLICA RESILIENTE"))
    assert "KB-IPR-001" not in {h.item.knowledge_id for h in hits}


def test_planner_never_proposes_blocked_knowledge_id(kb):
    plan = MonthlyPlanner(kb).build_plan(month="2027-01")
    assert "KB-IPR-001" not in {s.knowledge_id for s in plan.slots}


def test_editorial_qa_fails_a_blocked_piece():
    post = {
        "content_id": "TEST-01",
        "knowledge_id": "KB-IPR-001",
        "copy": {"hook": ITO_COPY, "body": "", "cta": "", "chars": len(ITO_COPY)},
        "editorial_fingerprint": {"hook_type": "risk", "cta_type": "commercial_contact",
                                  "editorial_archetype": "problem_impact_capability",
                                  "pain_category": "x", "primary_claim": "y"},
    }
    codes = {f.code for f in check_piece(post) if f.level == "FAIL"}
    assert "blocked_topic" in codes
    assert "blocked_topic_knowledge_id" in codes


# --- estado del mes ya armado -------------------------------------------------
def test_november_post_8_is_retired(bt):
    archive = json.loads(
        (CONFIG_DIR.parent / "content" / "archive" / "2026-11.json").read_text(encoding="utf-8")
    )
    post = next(p for p in archive["posts"] if p["content_id"] == "PLAN-KB-IPR-001-08")
    assert post.get("status") == "BLOCKED_TOPIC"
    assert post.get("do_not_publish") is True
    assert post.get("blocked_topic_id") == "BLK-001"


def test_november_post_8_takedown_is_tracked():
    """Se publicó el 2026-11-20 antes del veto: el retiro de LinkedIn es manual
    y queda registrado hasta que MKT lo confirme."""
    archive = json.loads(
        (CONFIG_DIR.parent / "content" / "archive" / "2026-11.json").read_text(encoding="utf-8")
    )
    post = next(p for p in archive["posts"] if p["content_id"] == "PLAN-KB-IPR-001-08")
    assert post.get("published_on") == "2026-11-20"
    assert post.get("takedown_required") is True
    assert post.get("takedown_status") in ("PENDIENTE", "RETIRADO")


def test_no_other_archived_post_uses_a_blocked_topic(bt):
    """Barrido de los meses ya archivados: ninguna otra pieza quedó dentro del veto."""
    offenders = []
    for path in sorted((CONFIG_DIR.parent / "content" / "archive").glob("*.json")):
        for post in json.loads(path.read_text(encoding="utf-8")).get("posts", []):
            c, g = post.get("copy") or {}, post.get("graphic") or {}
            blob = " ".join(str(x) for x in (
                c.get("full", ""), c.get("hook", ""), c.get("body", ""), c.get("cta", ""),
                post.get("subtheme", ""), g.get("svc", ""), g.get("msg", ""), g.get("baseline", ""),
            ))
            if bt.violations(blob) and post.get("status") != "BLOCKED_TOPIC":
                offenders.append(f"{path.stem}/{post.get('content_id')}")
    assert offenders == [], f"piezas archivadas con tema vetado sin marcar: {offenders}"


# --- fuentes que alimentan la redacción ---------------------------------------
# Archivos donde los términos vetados SÍ pueden aparecer: la definición del veto,
# su documentación, la evidencia del post retirado y los tests que lo verifican.
_ALLOWED_WITH_TERMS = {
    "config/blocked_topics.json",
    "config/topic_bank/expert_sources.json",      # claims DO_NOT_PUBLISH del tema
    "config/topic_bank/web_crosswalk.json",       # entradas marcadas como vetadas
    "config/topic_bank/web_services.json",        # extracción literal del sitio
    "knowledge/expert_sources/SRC-007_division_aguas_ley_21094.md",  # transcripción literal
    "knowledge/sales_intelligence/transport/metro.md",   # sección DO_NOT_PUBLISH
    "knowledge/sales_intelligence/transport/efe.md",     # sección DO_NOT_PUBLISH
    "tests/test_topic_bank.py",
    "tests/test_memory_unification.py",
    "tests/test_blocked_topics.py",
}
_SOURCE_DIRS = ("config", "knowledge", "state/plans", "content/archive")


def test_drafting_sources_do_not_reintroduce_blocked_terms(bt):
    """Las fuentes que alimentan la redacción no vuelven a traer el tema vetado.

    Un término vetado en config/ o knowledge/ llega al prompt de drafting o a la
    ideación. Si aparece en un archivo nuevo, se saca de ahí o se agrega a la lista
    de excepciones con su motivo (evidencia del veto, no material de redacción).
    """
    repo = CONFIG_DIR.parent
    offenders = []
    for folder in _SOURCE_DIRS:
        for f in sorted((repo / folder).rglob("*")):
            if not f.is_file() or f.suffix not in {".json", ".md", ".csv", ".txt"}:
                continue
            rel = f.relative_to(repo).as_posix()
            if rel in _ALLOWED_WITH_TERMS:
                continue
            text = f.read_text(encoding="utf-8", errors="replace")
            terms = sorted({v.term for v in bt.violations(text)})
            if not terms:
                continue
            # El post retirado conserva su texto como evidencia, ya marcado.
            if "BLOCKED_TOPIC" in text:
                continue
            offenders.append(f"{rel} -> {terms}")
    assert offenders == [], "fuentes con tema vetado sin marcar:\n" + "\n".join(offenders)

