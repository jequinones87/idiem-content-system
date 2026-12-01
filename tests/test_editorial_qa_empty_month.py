"""Un mes sin archivar no debe reventar el reporte editorial (fail closed, con motivo)."""
from idiem.editorial_qa import monthly_editorial_report


def test_month_without_archive_explains_instead_of_crashing():
    out = monthly_editorial_report("2099-01")
    assert "SIN DATOS" in out
    assert "no está archivado" in out
    assert "content/archive/2099-01.json" in out


def test_month_with_archive_still_reports():
    out = monthly_editorial_report("2026-11")
    assert "**POSTS:** 12" in out
    assert "## Arquetipos" in out
