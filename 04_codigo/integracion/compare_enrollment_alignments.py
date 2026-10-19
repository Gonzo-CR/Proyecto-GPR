"""F3: derive two clearly labeled energy-per-enrollment sensitivity scenarios.

Does not infer unique persons, campus assignment or a 'correct' academic-year
alignment. Requires already prepared CSV files. Original sources are read-only.

Run:
  python 04_codigo/limpieza/prepare_students.py
  python 04_codigo/limpieza/prepare_energy_campus.py
  python 04_codigo/integracion/compare_enrollment_alignments.py
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDENTS = ROOT / "02_datos_intermedios/limpieza/alumnos_matriculados_normalizados.csv"
ENERGY = ROOT / "02_datos_intermedios/limpieza/energia_anual_campus_desde_meses.csv"
STUDENTS_AUDIT = ROOT / "05_resultados/informes_auditoria/limpieza_alumnos_observaciones.json"
ENERGY_AUDIT = ROOT / "05_resultados/informes_auditoria/limpieza_energia_campus_observaciones.csv"
OUT = ROOT / "02_datos_intermedios/limpieza/sensibilidad_matriculas_dos_escenarios.csv"
REPORT = ROOT / "05_resultados/informes_auditoria/sensibilidad_matriculas_control.json"
FIELDS = ("anio", "escenario_alineacion", "curso_academico",
          "energia_upv_kwh", "matriculas", "kwh_por_matricula", "comparacion_comun")


def load_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def course_years(course: str):
    # The original enrollment series uses YYYY-YY, not a calendar-year field.
    import re
    match = re.fullmatch(r"(20\d{2})-(\d{2})", course)
    if not match:
        raise ValueError(f"unrecognized course {course!r}")
    start = int(match.group(1))
    end = start + 1
    if int(match.group(2)) != end % 100:
        raise ValueError(f"inconsistent course {course!r}")
    return start, end


def enrollment_totals(rows):
    totals = defaultdict(int)
    for row in rows:
        count = int(row["matriculas"])
        if count < 0:
            raise ValueError("negative enrollments")
        course_years(row["curso_academico"])
        totals[row["curso_academico"]] += count
    return dict(totals)


def energy_totals(rows):
    totals = defaultdict(float)
    keys = Counter()
    for row in rows:
        year = int(row["anio"])
        campus = row["campus"]
        key = year, campus
        keys[key] += 1
        amount = float(row["energia_kwh"])
        if not math.isfinite(amount) or amount < 0:
            raise ValueError("invalid energy")
        totals[year] += amount
    if any(v > 1 for v in keys.values()):
        raise ValueError("duplicate annual energy campus keys")
    return dict(totals)


def make_scenarios(energy_by_year, enrollment_by_course):
    mapped = {"inicio": {}, "fin": {}}
    for course, count in enrollment_by_course.items():
        start, end = course_years(course)
        mapped["inicio"][start] = (course, count)
        mapped["fin"][end] = (course, count)
    common = set(energy_by_year) & set(mapped["inicio"]) & set(mapped["fin"])
    records = []
    for scenario, table in mapped.items():
        for year in sorted(energy_by_year):
            match = table.get(year)
            course, count = match if match else ("", None)
            kpi = energy_by_year[year] / count if count and count > 0 else None
            records.append({
                "anio": year, "escenario_alineacion": scenario,
                "curso_academico": course,
                "energia_upv_kwh": energy_by_year[year],
                "matriculas": count if count is not None else "",
                "kwh_por_matricula": kpi if kpi is not None else "",
                "comparacion_comun": year in common,
            })
    return records, sorted(common)


def validate_diagnostics():
    if not STUDENTS_AUDIT.exists() or not ENERGY_AUDIT.exists():
        raise ValueError("Run student and campus-energy preparations first")
    student_report = json.loads(STUDENTS_AUDIT.read_text(encoding="utf-8"))
    if student_report.get("exceptions") or not student_report.get("ready_for_row_level_review"):
        raise ValueError("Student source has unresolved technical exceptions")
    with ENERGY_AUDIT.open(encoding="utf-8-sig", newline="") as file:
        observations = list(csv.DictReader(file))
    if observations:
        raise ValueError("Annual energy reconciliation has unresolved observations")


def prepare():
    validate_diagnostics()
    enrollments = enrollment_totals(load_csv(STUDENTS))
    energy = energy_totals(load_csv(ENERGY))
    if not enrollments or not energy:
        raise ValueError("Input series empty")
    records, common = make_scenarios(energy, enrollments)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)
    result = {
        "enrollment_course_count": len(enrollments),
        "energy_year_count": len(energy),
        "rows": len(records),
        "common_comparable_years": common,
        "notes": [
            "This is a sensitivity analysis; both mappings are approximations.",
            "Counts are enrollments by degree/centre, not verified unique students.",
            "No calendar years or missing counts are imputed.",
            "No UPV-wide employee-based intensities or campus enrollment allocations are inferred.",
        ],
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                      encoding="utf-8")
    print(f"Years of energy: {len(energy)}; academic courses: {len(enrollments)}")
    print(f"Scenario rows: {len(records)}; common comparison years: {common}")
    print(f"Output: {OUT.relative_to(ROOT)}")
    return result


if __name__ == "__main__":
    prepare()
