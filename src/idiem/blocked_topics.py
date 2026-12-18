"""Temas vetados para contenido público (capa de bloqueo editorial).

Un tema bloqueado NO se planifica, NO se recupera como evidencia, NO se redacta,
NO se grafica y NO pasa el QA editorial. Es una barrera transversal y fail-closed:
manda sobre 2A.2, reglas editoriales, brochures, web_services y Sales Intelligence.
Que un ``knowledge_id`` exista y sea trazable no lo habilita si su tema está vetado.

Las reglas viven fuera del código, en ``config/blocked_topics.json`` (CLAUDE.md
regla 11), y los archivos canónicos de ``data/`` nunca se modifican (regla 13).
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from .loader import CONFIG_DIR

BLOCKED_TOPICS_FILE = "blocked_topics.json"

BLOCKED = "BLOCKED"


def _fold(text: str) -> str:
    """Minúsculas sin acentos, para comparar 'Inspección' con 'inspeccion'."""
    nfkd = unicodedata.normalize("NFKD", text or "")
    return "".join(c for c in nfkd if not unicodedata.combining(c)).lower()


def _pattern(term: str) -> re.Pattern:
    """Término plegado como patrón con límites de palabra.

    Evita falsos positivos ('ITO' dentro de 'AUDITORIA', 'éxito' o 'circuito')
    y tolera espacios múltiples entre palabras.
    """
    parts = [re.escape(p) for p in _fold(term).split()]
    body = r"\s+".join(parts)
    return re.compile(rf"(?<![0-9a-z]){body}(?![0-9a-z])")


@dataclass(frozen=True)
class Violation:
    """Un término vetado encontrado en un texto destinado a publicarse."""

    topic_id: str
    label: str
    term: str
    reason: str

    def __str__(self) -> str:
        return f"{self.topic_id} ({self.label}): término vetado {self.term!r} — {self.reason}"


@dataclass
class BlockedTopic:
    id: str
    label: str
    status: str
    reason: str = ""
    scope: str = ""
    copy_terms: tuple[str, ...] = ()
    blocked_knowledge_ids: frozenset[str] = frozenset()
    blocked_web_ids: frozenset[str] = frozenset()
    blocked_offerings: tuple[str, ...] = ()
    needs_mkt_decision: tuple[str, ...] = ()
    _patterns: tuple[tuple[str, re.Pattern], ...] = field(default=(), repr=False)

    @property
    def is_blocking(self) -> bool:
        return self.status == BLOCKED

    def violations(self, text: str) -> list[Violation]:
        if not self.is_blocking or not text:
            return []
        folded = _fold(text)
        out: list[Violation] = []
        for term, pat in self._patterns:
            if pat.search(folded):
                out.append(Violation(self.id, self.label, term, self.reason))
        return out


@dataclass
class BlockedTopics:
    """Registro cargado de temas vetados."""

    topics: tuple[BlockedTopic, ...] = ()

    # --- consultas -----------------------------------------------------------
    @property
    def active(self) -> list[BlockedTopic]:
        return [t for t in self.topics if t.is_blocking]

    @property
    def blocked_knowledge_ids(self) -> frozenset[str]:
        ids: set[str] = set()
        for t in self.active:
            ids |= t.blocked_knowledge_ids
        return frozenset(ids)

    @property
    def blocked_web_ids(self) -> frozenset[str]:
        ids: set[str] = set()
        for t in self.active:
            ids |= t.blocked_web_ids
        return frozenset(ids)

    def is_blocked_knowledge_id(self, knowledge_id: str) -> bool:
        return knowledge_id in self.blocked_knowledge_ids

    def is_blocked_web_id(self, web_id: str) -> bool:
        return web_id in self.blocked_web_ids

    def topic_for_knowledge_id(self, knowledge_id: str) -> BlockedTopic | None:
        for t in self.active:
            if knowledge_id in t.blocked_knowledge_ids:
                return t
        return None

    def violations(self, text: str) -> list[Violation]:
        """Todos los términos vetados presentes en ``text`` (orden estable)."""
        out: list[Violation] = []
        for t in self.active:
            out.extend(t.violations(text))
        return out

    def is_publishable(self, text: str) -> bool:
        return not self.violations(text)

    # --- barreras ------------------------------------------------------------
    def assert_publishable(self, text: str, *, where: str = "copy") -> None:
        """Falla cerrado si el texto publicable toca un tema vetado."""
        found = self.violations(text)
        if found:
            detail = "; ".join(str(v) for v in found)
            raise ValueError(f"Tema vetado en {where}: {detail}")

    def assert_knowledge_id_allowed(self, knowledge_id: str) -> None:
        topic = self.topic_for_knowledge_id(knowledge_id)
        if topic is not None:
            raise ValueError(
                f"knowledge_id {knowledge_id} pertenece a un tema vetado "
                f"({topic.id} — {topic.label}): {topic.reason}"
            )

    def filter_knowledge_ids(self, knowledge_ids) -> list[str]:
        """Los ids que sí se pueden usar, preservando el orden de entrada."""
        blocked = self.blocked_knowledge_ids
        return [k for k in knowledge_ids if k not in blocked]


def _as_tuple(value) -> tuple:
    if not value:
        return ()
    if isinstance(value, str):
        return (value,)
    return tuple(value)


def load_blocked_topics(path: Path | None = None) -> BlockedTopics:
    """Carga ``config/blocked_topics.json``.

    Si el archivo no existe, devuelve un registro vacío (no bloquea nada): la
    capa es aditiva y su ausencia no debe romper el pipeline existente.
    """
    p = path or (CONFIG_DIR / BLOCKED_TOPICS_FILE)
    if not p.exists():
        return BlockedTopics()
    data = json.loads(p.read_text(encoding="utf-8"))
    topics: list[BlockedTopic] = []
    for raw in data.get("topics", []):
        terms = _as_tuple(raw.get("copy_terms"))
        topics.append(
            BlockedTopic(
                id=raw.get("id", "?"),
                label=raw.get("label", ""),
                status=raw.get("status", BLOCKED),
                reason=raw.get("reason", ""),
                scope=raw.get("scope", ""),
                copy_terms=terms,
                blocked_knowledge_ids=frozenset(_as_tuple(raw.get("blocked_knowledge_ids"))),
                blocked_web_ids=frozenset(_as_tuple(raw.get("blocked_web_ids"))),
                blocked_offerings=_as_tuple(raw.get("blocked_offerings")),
                needs_mkt_decision=_as_tuple(raw.get("needs_mkt_decision")),
                _patterns=tuple((t, _pattern(t)) for t in terms),
            )
        )
    return BlockedTopics(topics=tuple(topics))


_CACHE: BlockedTopics | None = None


def blocked_topics() -> BlockedTopics:
    """Registro compartido (cargado una vez por proceso)."""
    global _CACHE
    if _CACHE is None:
        _CACHE = load_blocked_topics()
    return _CACHE


def reset_cache() -> None:  # pragma: no cover - utilidad de tests
    global _CACHE
    _CACHE = None


def _cli(argv: list[str] | None = None) -> int:  # pragma: no cover - utilidad
    """Revisa un texto contra los temas vetados.

      PYTHONPATH=src python3 -m idiem.blocked_topics "texto del post"
      cat copy.txt | PYTHONPATH=src python3 -m idiem.blocked_topics

    Devuelve 0 si el texto es publicable, 1 si toca un tema vetado.
    """
    import sys

    argv = sys.argv[1:] if argv is None else argv
    text = " ".join(argv) if argv else sys.stdin.read()
    registry = blocked_topics()
    found = registry.violations(text)
    if not found:
        activos = ", ".join(t.id for t in registry.active) or "ninguno"
        print(f"OK — sin temas vetados (vetos activos: {activos}).")
        return 0
    print("BLOQUEADO — el texto toca temas vetados:")
    for v in found:
        print(f"  - {v}")
    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(_cli())
