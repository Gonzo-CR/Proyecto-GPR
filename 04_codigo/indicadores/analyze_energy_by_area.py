"""SCRUM-59: calendar-year only area intensity analysis by campus.

Never combines academic-year enrollment datasets, nor infers constructed area
from an unverified energy numerator. Existing official ratios are kept separate.
Run: python 04_codigo/indicadores/analyze_energy_by_area.py
"""
from __future__ import annotations
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "03_datos_procesados/integracion/dataset_anual_campus.csv"
MAIN = ROOT / "05_resultados/tablas/SCRUM-59_superficie_2019_2024.csv"
REVIEW = ROOT / "05_resultados/tablas/SCRUM-59_revision_2025.csv"
MAIN_FIELDS = ("anio_natural", "campus", "energia_anual_kwh_referencia",
               "energia_total_kwh_m2", "energia_red_kwh_m2",
               "variacion_total_m2_pct_vs_anterior", "variacion_red_m2_pct_vs_anterior",
               "compatibilidad_absoluto_total", "alerta_calidad")
REVIEW_FIELDS = ("anio_natural", "campus", "energia_anual_kwh_referencia",
                 "energia_total_kwh_m2", "energia_red_kwh_m2",
                 "alerta_calidad", "incluir_en_tendencia_principal")
CAMPUSES = ("ALCOI", "GANDIA", "VERA")


def parse_nonnegative(value, label):
    if value is None or str(value).strip() == "":
        raise ValueError(f"Missing {label}")
    try:
        number = Decimal(str(value))
    except (InvalidOperation, TypeError) as exc:
        raise ValueError(f"Invalid {label}") from exc
    if not number.is_finite() or number < 0:
        raise ValueError(f"Invalid {label}")
    return number


def fmt(value, places=2):
    if value is None:
        return ""
    return str(value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


def compare(value, earlier):
    return fmt((value / earlier - 1) * 100) if earlier > 0 else ""


def analyze(rows):
    """Return (2019–24 main records, separately reviewed 2025 records)."""
    by_key = {}
    for row in rows:
        year = int(row["anio"])
        campus = row["campus"]
        if year not in range(2019, 2026):
            continue
        if campus not in CAMPUSES or (year, campus) in by_key:
            raise ValueError(f"Unknown campus or duplicate record: {year}/{campus}")
        by_key[year, campus] = {
            "absolute": parse_nonnegative(row["energia_anual_kwh"], "absolute campus energy"),
            "total": parse_nonnegative(row["energia_total_kwh_m2"], "total energy per m2"),
            "grid": parse_nonnegative(row["energia_red_kwh_m2"], "grid energy per m2"),
        }
    expected = {(y, c) for y in range(2019, 2026) for c in CAMPUSES}
    if set(by_key) != expected:
        raise ValueError(f"Missing campus/calendar-year keys: {sorted(expected - set(by_key))}")

    def warning(current):
        difference = current["grid"] - current["total"]
        if difference > Decimal("0.1"):
            return "total_inferior_a_red_revision_obligatoria"
        if difference > 0:
            return "ligera_diferencia_posible_redondeo_revisar"
        return ""

    main = []
    for year in range(2019, 2025):
        for campus in CAMPUSES:
            current = by_key[year, campus]
            previous = by_key.get((year-1, campus))
            main.append({
                "anio_natural": year,
                "campus": campus,
                "energia_anual_kwh_referencia": fmt(current["absolute"], 1),
                "energia_total_kwh_m2": fmt(current["total"]),
                "energia_red_kwh_m2": fmt(current["grid"]),
                "variacion_total_m2_pct_vs_anterior":
                    compare(current["total"], previous["total"]) if previous else "",
                "variacion_red_m2_pct_vs_anterior":
                    compare(current["grid"], previous["grid"]) if previous else "",
                "compatibilidad_absoluto_total": "no_verificada",
                "alerta_calidad": warning(current),
            })
    review = []
    for campus in CAMPUSES:
        current = by_key[2025, campus]
        review.append({
            "anio_natural": 2025, "campus": campus,
            "energia_anual_kwh_referencia": fmt(current["absolute"], 1),
            "energia_total_kwh_m2": fmt(current["total"]),
            "energia_red_kwh_m2": fmt(current["grid"]),
            "alerta_calidad": warning(current) or "separado_por_decision_metodologica",
            "incluir_en_tendencia_principal": "no",
        })
    return main, review


def write_csv(path, columns, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


def prepare():
    with SOURCE.open(encoding="utf-8-sig", newline="") as handle:
        main, review = analyze(csv.DictReader(handle))
    write_csv(MAIN, MAIN_FIELDS, main)
    write_csv(REVIEW, REVIEW_FIELDS, review)
    print(f"Main records: {len(main)}, separate 2025 quality rows: {len(review)}")
    return main, review


if __name__ == "__main__":
    prepare()
