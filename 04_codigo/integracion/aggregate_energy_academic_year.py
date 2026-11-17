"""Sprint 2: calculate UPV energy per academic year from monthly energy and cleaned enrollments.

Monthly source is versioned. Enrollment rows are re-created locally via
prepare_students.py, audited, and aggregated by course; old calendar-year
enrollment scenarios are NEVER input to this calculation.

Outputs:
  dataset_upv_por_curso_academico.csv  (one row per course)
  auditoria_energia_meses_por_curso.csv (twelve auditable rows per course)
"""
from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MONTHLY = ROOT / "03_datos_procesados/integracion/energia_mensual_upv_normalizada.csv"
STUDENTS = ROOT / "02_datos_intermedios/limpieza/alumnos_matriculados_normalizados.csv"
STUDENTS_AUDIT = ROOT / "05_resultados/informes_auditoria/limpieza_alumnos_observaciones.json"
OUTPUT = ROOT / "03_datos_procesados/integracion/dataset_upv_por_curso_academico.csv"
DETAIL = ROOT / "03_datos_procesados/integracion/auditoria_energia_meses_por_curso.csv"
FIELDS = ("curso_academico", "inicio", "fin", "meses_energia", "energia_upv_kwh",
          "matriculas", "kwh_por_matricula", "criterio_temporal")
DETAIL_FIELDS = ("curso_academico", "orden_mes", "anio", "mes", "energia_kwh",
                 "archivo_origen", "bloque", "energia_acumulada_kwh")


def read_rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def course_start(course):
    match = re.fullmatch(r"(20\d{2})-(\d{2})", str(course))
    if not match or int(match.group(2)) != (int(match.group(1)) + 1) % 100:
        raise ValueError(f"Invalid course: {course!r}")
    return int(match.group(1))


def course_months(course):
    start = course_start(course)
    return ([(start, month) for month in range(9, 13)]
            + [(start + 1, month) for month in range(1, 9)])


def enrollment_totals(student_rows):
    """Use every valid enrollment row; count degree/course enrollments, not persons."""
    totals = defaultdict(int)
    if not student_rows:
        raise ValueError("No cleaned enrollment observations")
    for row in student_rows:
        course = str(row["curso_academico"]).strip()
        course_start(course)
        try:
            count = int(row["matriculas"])
        except (ValueError, TypeError) as exc:
            raise ValueError(f"Invalid enrollment for {course}: {row['matriculas']!r}") from exc
        if count < 0:
            raise ValueError(f"Negative enrollment count: {course}")
        totals[course] += count
    for course, count in totals.items():
        if count <= 0:
            raise ValueError(f"Zero total enrollments: {course}")
    return dict(totals)


def aggregate(monthly_rows, student_rows):
    """Return (summary, detail); fail on absent/duplicate months, bad data."""
    energy = {}
    for row in monthly_rows:
        year, month = int(row["anio"]), int(row["mes"])
        key = (year, month)
        try:
            amount = Decimal(row["energia_kwh"])
        except (InvalidOperation, TypeError) as exc:
            raise ValueError(f"Invalid monthly energy {key}") from exc
        if not 1 <= month <= 12 or key in energy or not amount.is_finite() or amount < 0:
            raise ValueError(f"Invalid or duplicate energy month: {key}")
        source = str(row.get("archivo_origen") or "").strip()
        if not source:
            raise ValueError(f"Missing source filename for {key}")
        energy[key] = (amount, source)

    enrollments = enrollment_totals(student_rows)
    summary, detail = [], []
    for course in sorted(enrollments, key=course_start):
        months = course_months(course)
        missing = [key for key in months if key not in energy]
        if missing:
            raise ValueError(f"Missing months for {course}: {missing}")
        start = course_start(course)
        accumulated = Decimal(0)
        for index, (year, month) in enumerate(months, start=1):
            amount, filename = energy[(year, month)]
            accumulated += amount
            detail.append({
                "curso_academico": course, "orden_mes": index,
                "anio": year, "mes": month, "energia_kwh": str(amount),
                "archivo_origen": filename,
                "bloque": "septiembre-diciembre" if index <= 4 else "enero-agosto",
                "energia_acumulada_kwh": str(accumulated),
            })
        total = accumulated
        summary.append({
            "curso_academico": course, "inicio": f"{start}-09",
            "fin": f"{start + 1}-08", "meses_energia": len(months),
            "energia_upv_kwh": str(total), "matriculas": enrollments[course],
            "kwh_por_matricula": str(total / Decimal(enrollments[course])),
            "criterio_temporal": "septiembre-agosto",
        })
    return summary, detail


def validate_student_audit(path=STUDENTS_AUDIT):
    if not path.is_file():
        raise ValueError("Enrollment audit missing: run prepare_students.py first")
    report = json.loads(path.read_text(encoding="utf-8"))
    if report.get("exceptions") or not report.get("ready_for_row_level_review"):
        raise ValueError("Enrollment audit has unresolved technical exceptions")


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def prepare():
    validate_student_audit()
    summary, detail = aggregate(read_rows(MONTHLY), read_rows(STUDENTS))
    write_csv(OUTPUT, summary, FIELDS)
    write_csv(DETAIL, detail, DETAIL_FIELDS)
    print(f"Courses: {len(summary)}; audited monthly rows: {len(detail)}")
    print(f"Outputs: {OUTPUT.relative_to(ROOT)} and {DETAIL.relative_to(ROOT)}")
    return summary, detail


if __name__ == "__main__":
    prepare()
