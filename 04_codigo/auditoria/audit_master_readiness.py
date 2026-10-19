"""SCRUM-25: reproducible, read-only diagnostics before building master datasets.

No values are imputed, removed or mapped across academic/calendar years.
Run from anywhere: python 04_codigo/auditoria/audit_master_readiness.py
"""
from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "01_datos_originales"
OUT = ROOT / "05_resultados/informes_auditoria/master_readiness.json"

ENERGY_FAMILIES = {
    "monthly_upv": ("energia/consumo_mensual_upv", ("year", "month")),
    "monthly_campus": ("energia/consumo_mensual_campus", ("year", "month", "campus")),
    "annual_upv": ("energia/consumo_anual_upv", ("year",)),
    "annual_campus": ("energia/consumo_anual_campus", ("year", "campus")),
}
CAMPUS_ALIASES = {
    "ALCOI": "ALCOI", "ALCOY": "ALCOI",
    "GANDIA": "GANDIA", "GANDÍA": "GANDIA",
    "VERA": "VERA", "VERA (VALENCIA)": "VERA",
}


def decimal_number(value: str) -> float:
    value = value.strip().replace(" ", "")
    if not value:
        raise ValueError("empty numeric value")
    # The source uses Spanish decimal commas; separators must be inspected.
    if "," in value:
        value = value.replace(".", "").replace(",", ".")
    return float(value)


def integer_number(value: str) -> int:
    number = decimal_number(value)
    if not number.is_integer():
        raise ValueError(f"non-integer value: {value!r}")
    return int(number)


def campus_name(value: str) -> str | None:
    # Unknown variants are deliberately NOT assigned to a campus.
    return CAMPUS_ALIASES.get(value.strip().upper())


def read_csv(path: Path) -> list[dict[str, str]]:
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin1"):
        try:
            with path.open(encoding=encoding, newline="") as handle:
                return list(csv.DictReader(handle, delimiter=";"))
        except UnicodeDecodeError:
            continue
    raise ValueError(f"No supported encoding: {path}")


def inspect_energy_family(folder: Path, dimensions: tuple[str, ...]):
    issues = []
    records = []
    occurrences = Counter()
    for file in sorted(folder.glob("*.csv")):
        for row_number, row in enumerate(read_csv(file), start=2):
            try:
                year = integer_number(row["PERIODO"])
                month = integer_number(row["MES"]) if "month" in dimensions else None
                if month is not None and not 1 <= month <= 12:
                    raise ValueError("month outside 1..12")
                raw_campus = row.get("CAMPUS", "") if "campus" in dimensions else ""
                campus = campus_name(raw_campus) if "campus" in dimensions else None
                if "campus" in dimensions and campus is None:
                    issues.append(f"{file.name}:{row_number}: unknown campus {raw_campus!r}")
                    continue
                value = decimal_number(row["VALOR"])
                if not 0 <= value < float("inf"):
                    raise ValueError("invalid or negative measurement")
                record = {"year": year, "month": month, "campus": campus, "value": value}
                key = tuple(record[part] for part in dimensions)
                occurrences[key] += 1
                records.append(record)
            except (ValueError, KeyError, OverflowError) as exc:
                issues.append(f"{file.name}:{row_number}: {exc}")
    duplicates = [{"key": list(key), "count": count}
                  for key, count in sorted(occurrences.items()) if count > 1]
    return records, duplicates, issues


def inspect_students():
    folder = RAW / "universidad/alumnos_matriculados"
    course_counts = Counter()
    key_counts = Counter()
    problems = []
    for file in sorted(folder.glob("*.csv")):
        for line, row in enumerate(read_csv(file), 2):
            course = row.get("CURSO", "").strip()
            try:
                count = integer_number(row["NUMERO_ALUMNOS_MATRICULADOS"])
                if count < 0:
                    raise ValueError("negative enrollment")
                course_counts[course] += 1
                key_counts[(course, row["COD_RUCT"], row["CENTRO"])] += 1
            except (ValueError, KeyError) as exc:
                problems.append(f"{file.name}:{line}: {exc}")
    duplicate_keys = [{"course": k[0], "cod_ruct": k[1], "centre": k[2], "count": v}
                      for k, v in key_counts.items() if v > 1]
    return {"rows_by_academic_year": dict(sorted(course_counts.items())),
            "duplicate_candidate_keys": duplicate_keys, "issues": problems,
            "note": "These are enrolments by degree/centre, not verified unique students."}


def audit():
    families = {}
    for name, (subfolder, dimensions) in ENERGY_FAMILIES.items():
        records, duplicates, issues = inspect_energy_family(RAW / subfolder, dimensions)
        families[name] = {"records": records, "duplicate_keys": duplicates, "issues": issues}

    monthly = families["monthly_upv"]["records"]
    campus_monthly = families["monthly_campus"]["records"]
    annual = families["annual_upv"]["records"]
    campus_annual = families["annual_campus"]["records"]
    values = defaultdict(dict)
    for label, records, key_function in (
        ("monthly_upv", monthly, lambda r: r["year"]),
        ("monthly_campus", campus_monthly, lambda r: r["year"]),
        ("annual_upv", annual, lambda r: r["year"]),
        ("annual_campus", campus_annual, lambda r: r["year"]),
    ):
        totals = defaultdict(float)
        for row in records:
            totals[key_function(row)] += row["value"]
        values[label] = dict(totals)

    years = sorted(set().union(*(set(v) for v in values.values())))
    reconciliation = []
    for year in years:
        measures = {source: total.get(year) for source, total in values.items()}
        available = [value for value in measures.values() if value is not None]
        reconciliation.append({
            "year": year,
            "totals_kwh": measures,
            "match_within_1_kwh": len(available) == 4 and max(available) - min(available) <= 1,
        })

    monthly_counts = Counter(r["year"] for r in monthly)
    campus_counts = Counter(r["year"] for r in campus_monthly)
    annual_counts = Counter(r["year"] for r in annual)
    annual_campus_counts = Counter(r["year"] for r in campus_annual)
    coverage = [{
        "year": year,
        "monthly_upv_rows": monthly_counts[year],
        "monthly_campus_rows": campus_counts[year],
        "annual_upv_rows": annual_counts[year],
        "annual_campus_rows": annual_campus_counts[year],
        "expected": {"monthly_upv": 12, "monthly_campus": 36,
                     "annual_upv": 1, "annual_campus": 3},
    } for year in years]

    return {
        "note": "Diagnostic report only: no data cleaning or methodological decisions.",
        "energy_families": {
            name: {"record_count": len(data["records"]),
                   "duplicate_keys": data["duplicate_keys"], "issues": data["issues"]}
            for name, data in families.items()},
        "energy_year_coverage": coverage,
        "energy_annual_reconciliation": reconciliation,
        "student_data": inspect_students(),
    }


def main():
    report = audit()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"SCRUM-25 diagnostic written to: {OUT.relative_to(ROOT)}")
    for name, entry in report["energy_families"].items():
        print(f"{name}: {entry['record_count']} rows, "
              f"{len(entry['duplicate_keys'])} duplicate keys, {len(entry['issues'])} issues")
    mismatches = [r["year"] for r in report["energy_annual_reconciliation"]
                  if not r["match_within_1_kwh"]]
    print(f"Annual energy reconciliation mismatches: {mismatches}")
    print(f"Student candidate-key duplicates: "
          f"{len(report['student_data']['duplicate_candidate_keys'])}")


if __name__ == "__main__":
    main()
