"""Sprint 2: sum monthly UPV energy over September-August academic years.

Read-only input: existing processed monthly UPV energy and annual master
(enrollment course/count columns only, never the old calendar-year ratios).
"""
import csv
import re
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MONTHLY = ROOT / "03_datos_procesados/integracion/energia_mensual_upv_normalizada.csv"
MASTER = ROOT / "03_datos_procesados/integracion/dataset_maestro_upv_anual.csv"
OUTPUT = ROOT / "03_datos_procesados/integracion/dataset_upv_por_curso_academico.csv"
FIELDS = ("curso_academico", "inicio", "fin", "meses_energia", "energia_upv_kwh",
          "matriculas", "kwh_por_matricula", "criterio_temporal")


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def course_start(course):
    match = re.fullmatch(r"(20\d{2})-(\d{2})", course)
    if not match or int(match.group(2)) != (int(match.group(1)) + 1) % 100:
        raise ValueError(f"Invalid course: {course}")
    return int(match.group(1))


def course_months(course):
    start = course_start(course)
    return ([(start, m) for m in range(9, 13)]
            + [(start + 1, m) for m in range(1, 9)])


def aggregate(monthly_rows, master_rows):
    energy = {}
    for row in monthly_rows:
        year, month = int(row["anio"]), int(row["mes"])
        key = (year, month)
        amount = Decimal(row["energia_kwh"])
        if not 1 <= month <= 12 or key in energy or not amount.is_finite() or amount < 0:
            raise ValueError(f"Invalid/duplicate energy month: {key}")
        energy[key] = amount

    enrollments = {}
    for row in master_rows:
        course = (row.get("curso_inicio") or "").strip()
        if not course:
            continue
        course_start(course)
        if course in enrollments:
            raise ValueError(f"Duplicate enrollment course: {course}")
        count = int(row["matriculas_inicio"])
        if count <= 0:
            raise ValueError(f"Invalid enrollment count: {course}")
        enrollments[course] = count
    if not enrollments:
        raise ValueError("No enrollment observations")

    result = []
    for course in sorted(enrollments, key=course_start):
        months = course_months(course)
        missing = [key for key in months if key not in energy]
        if missing:
            raise ValueError(f"Missing months for {course}: {missing}")
        total = sum((energy[key] for key in months), Decimal(0))
        start = course_start(course)
        result.append({
            "curso_academico": course, "inicio": f"{start}-09",
            "fin": f"{start+1}-08", "meses_energia": 12,
            "energia_upv_kwh": str(total), "matriculas": enrollments[course],
            "kwh_por_matricula": str(total / Decimal(enrollments[course])),
            "criterio_temporal": "septiembre-agosto",
        })
    return result


def prepare():
    rows = aggregate(read_rows(MONTHLY), read_rows(MASTER))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Academic years: {len(rows)}; output: {OUTPUT.relative_to(ROOT)}")
    return rows


if __name__ == "__main__":
    prepare()
