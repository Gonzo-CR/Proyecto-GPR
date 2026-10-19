"""SCRUM-25: non-destructive audit of annual campus indicator families.

Reports missing campus/year observations, candidate key repetitions,
unknown names, parse problems, negative values and recorded zeros.
It makes NO imputation, filtering, interpretation or year alignment.

Run: python 04_codigo/auditoria/audit_other_families.py
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

from audit_master_readiness import RAW, ROOT, campus_name, decimal_number, integer_number, read_csv

OUTPUT = ROOT / "05_resultados/informes_auditoria/other_families_readiness.json"

# The seven remaining campus/year indicator families, excluding students
# (students are already audited by audit_master_readiness.py).
FAMILIES = {
    "total_energy_per_area": "energia/consumo_total_por_superficie",
    "grid_energy_per_area": "energia/energia_red_por_superficie",
    "renewable_energy_per_employee": "energia/energia_renovable_por_trabajador",
    "indirect_emissions_per_employee": "emisiones/emisiones_indirectas",
    "direct_emissions_per_employee": "emisiones/emisiones_directas_complementarias",
    "built_area_per_employee": "universidad/superficie_por_trabajador",
}

CAMPUSES = ("ALCOI", "GANDIA", "VERA")


def inspect_indicator_family(directory: Path) -> dict:
    """Inspect each annual campus indicator without modifying any value."""
    observations = []
    issues = []
    candidate_keys = Counter()
    year_campus = defaultdict(set)
    zeros = []
    files = sorted(directory.glob("*.csv"))
    if not files:
        issues.append({"kind": "no_source_files", "path": str(directory.relative_to(ROOT))})
    for file in files:
        try:
            rows = read_csv(file)
        except (OSError, ValueError) as exc:
            issues.append({"kind": "unreadable_file", "file": file.name, "detail": str(exc)})
            continue
        for line, row in enumerate(rows, start=2):
            location = {"file": file.name, "line": line}
            try:
                year = integer_number(row["PERIODO"])
                original_campus = row["CAMPUS"]
                campus = campus_name(original_campus)
                if campus is None:
                    issues.append({**location, "kind": "unknown_campus", "value": original_campus})
                    continue
                value = decimal_number(row["VALOR"])
                if not 0 <= value < float("inf"):
                    issues.append({**location, "kind": "invalid_measurement", "value": row["VALOR"]})
                    continue
            except (ValueError, KeyError, TypeError, OverflowError) as exc:
                issues.append({**location, "kind": "invalid_row", "detail": str(exc)})
                continue
            key = (year, campus)
            candidate_keys[key] += 1
            year_campus[year].add(campus)
            observations.append({"year": year, "campus": campus, "value": value})
            if value == 0:
                zeros.append({**location, "year": year, "campus": campus})
    years = sorted(year_campus)
    # Report missing campus/year cells ONLY between first and last observed years.
    # Years preceding the source's first measurement are outside observed coverage.
    missing = [
        {"year": year, "campus": campus}
        for year in range(years[0], years[-1] + 1)
        for campus in CAMPUSES
        if (year, campus) not in candidate_keys
    ] if years else []
    duplicates = [
        {"year": year, "campus": campus, "count": count}
        for (year, campus), count in sorted(candidate_keys.items())
        if count > 1
    ]
    return {
        "source_file_count": len(files),
        "record_count": len(observations),
        "first_observed_year": years[0] if years else None,
        "last_observed_year": years[-1] if years else None,
        "observed_years": years,
        "campuses_per_year": {str(year): sorted(campuses)
                              for year, campuses in sorted(year_campus.items())},
        "missing_year_campus_within_observed_span": missing,
        "candidate_key_duplicates": duplicates,
        "zero_observations": zeros,
        "issues": issues,
    }


def audit_all() -> dict:
    return {
        "policy": "A: report only, do not change, fill, drop or reinterpret source values",
        "notes": [
            "Missing campus/year cells are diagnostic, not assumed to be zero.",
            "Zeros are source values, not automatically errors.",
            "No years are matched to academic terms.",
            "Per-employee and per-area ratios cannot be summed or averaged into UPV totals without justified weights.",
            "Observed coverage is not a guarantee of complete reporting or a consistent methodology.",
        ],
        "families": {
            name: inspect_indicator_family(RAW / folder)
            for name, folder in FAMILIES.items()
        },
    }


def main():
    result = audit_all()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"SCRUM-25 indicator audit: {OUTPUT.relative_to(ROOT)}")
    for name, item in result["families"].items():
        print(f"{name}: {item['record_count']} rows; "
              f"{len(item['missing_year_campus_within_observed_span'])} missing campus-years; "
              f"{len(item['candidate_key_duplicates'])} repeated keys; "
              f"{len(item['zero_observations'])} zeros; {len(item['issues'])} parse/structure issues")


if __name__ == "__main__":
    main()
