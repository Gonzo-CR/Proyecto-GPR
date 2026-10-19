"""F3: build separate UPV annual and campus annual master tables.

Two enrollment alignments are explicit. No student-to-campus allocation,
missing-value imputation, or averaging of campus ratios.
Run prerequisites: prepare_students.py, prepare_energy_campus.py,
prepare_normalized_indicators.py, compare_enrollment_alignments.py.
Then: python 04_codigo/integracion/build_master_datasets.py
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INTER = ROOT / "02_datos_intermedios/limpieza"
ENERGY_FILE = INTER / "energia_anual_campus_desde_meses.csv"
SENS_FILE = INTER / "sensibilidad_matriculas_dos_escenarios.csv"
IND_DIR = INTER / "indicadores"
IND_AUDIT = ROOT / "05_resultados/informes_auditoria/limpieza_indicadores_observaciones.json"
ENERGY_AUDIT = ROOT / "05_resultados/informes_auditoria/limpieza_energia_campus_observaciones.csv"
SENS_AUDIT = ROOT / "05_resultados/informes_auditoria/sensibilidad_matriculas_control.json"
OUTPUT = ROOT / "03_datos_procesados/integracion"
CONTROL = ROOT / "05_resultados/informes_auditoria/master_datasets_control.json"

INDICATORS = (
    "energia_total_kwh_m2", "energia_red_kwh_m2",
    "renovable_kwh_trabajador", "emisiones_indirectas_tco2e_trabajador",
    "emisiones_directas_tco2e_trabajador", "superficie_m2_trabajador",
)
CAMPUSES = ("ALCOI", "GANDIA", "VERA")
CAMPUS_FIELDS = ("anio", "campus", "energia_anual_kwh") + INDICATORS
UPV_FIELDS = ("anio", "energia_upv_kwh", "energia_upv_gwh",
              "curso_inicio", "matriculas_inicio", "kwh_por_matricula_inicio",
              "curso_fin", "matriculas_fin", "kwh_por_matricula_fin",
              "comparacion_comun", "diferencia_kwh_por_matricula_fin_menos_inicio",
              "diferencia_relativa_pct_fin_vs_inicio")


def load_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def positive_number(value):
    v = float(value)
    if not math.isfinite(v) or v < 0:
        raise ValueError(f"invalid numeric measurement: {value!r}")
    return v


def unique_rows(rows, key_fields, label):
    index = {}
    for row in rows:
        key = tuple(row[field] for field in key_fields)
        if key in index:
            raise ValueError(f"{label}: duplicate key {key}")
        index[key] = row
    return index


def build_campus(energy_rows, indicator_rows):
    """Left join onto energy campus-year keys; absent indicator is a blank cell."""
    energy = unique_rows(energy_rows, ("anio", "campus"), "annual energy")
    if not energy:
        raise ValueError("No annual campus energy observations")
    result = {}
    for (year, campus), source in energy.items():
        if campus not in CAMPUSES:
            raise ValueError(f"Unknown energy campus: {campus}")
        value = positive_number(source["energia_kwh"])
        result[(year, campus)] = {"anio": int(year), "campus": campus,
                                  "energia_anual_kwh": value,
                                  **{name: "" for name in INDICATORS}}
    for name in INDICATORS:
        table = unique_rows(indicator_rows[name], ("anio", "campus"), name)
        for (year, campus), entry in table.items():
            if campus not in CAMPUSES:
                raise ValueError(f"{name}: unknown campus {campus}")
            value = positive_number(entry["valor"])
            if (year, campus) not in result:
                raise ValueError(f"{name}: key outside energy coverage: {(year, campus)}")
            result[(year, campus)][name] = value
    return [result[key] for key in sorted(result)]


def build_upv(campus_rows, scenario_rows):
    totals = defaultdict(float)
    for row in campus_rows:
        totals[int(row["anio"])] += positive_number(row["energia_anual_kwh"])
    scenarios = unique_rows(scenario_rows, ("anio", "escenario_alineacion"),
                            "enrollment scenario")
    result = []
    for year in sorted(totals):
        aligned = {}
        for scenario in ("inicio", "fin"):
            source = scenarios.get((str(year), scenario))
            if source is None:
                raise ValueError(f"Missing scenario row: {year} / {scenario}")
            if not math.isclose(positive_number(source["energia_upv_kwh"]),
                                totals[year], abs_tol=0.000001):
                raise ValueError(f"Energy mismatch in scenario {year}/{scenario}")
            count = source["matriculas"]
            kpi = source["kwh_por_matricula"]
            if count != "":
                n = int(count)
                if n <= 0 or kpi == "":
                    raise ValueError("Invalid scenario denominator or KPI")
                if not math.isclose(positive_number(kpi), totals[year] / n,
                                    rel_tol=1e-10, abs_tol=0.000001):
                    raise ValueError("Mismatching scenario KPI")
            elif kpi != "":
                raise ValueError("KPI present without denominator")
            aligned[scenario] = source

        a, b = aligned["inicio"], aligned["fin"]
        both = a["kwh_por_matricula"] != "" and b["kwh_por_matricula"] != ""
        ka = float(a["kwh_por_matricula"]) if both else None
        kb = float(b["kwh_por_matricula"]) if both else None
        if a["comparacion_comun"] == "True" or b["comparacion_comun"] == "True":
            if not both:
                raise ValueError("Scenario marks common comparison without KPIs")
        result.append({
            "anio": year, "energia_upv_kwh": totals[year],
            "energia_upv_gwh": totals[year] / 1_000_000,
            "curso_inicio": a["curso_academico"],
            "matriculas_inicio": a["matriculas"],
            "kwh_por_matricula_inicio": a["kwh_por_matricula"],
            "curso_fin": b["curso_academico"],
            "matriculas_fin": b["matriculas"],
            "kwh_por_matricula_fin": b["kwh_por_matricula"],
            "comparacion_comun": both,
            "diferencia_kwh_por_matricula_fin_menos_inicio": kb - ka if both else "",
            "diferencia_relativa_pct_fin_vs_inicio":
                (kb / ka - 1) * 100 if both and ka > 0 else "",
        })
    return result


def validate_reports():
    for path in (ENERGY_FILE, SENS_FILE, IND_AUDIT, ENERGY_AUDIT, SENS_AUDIT):
        if not path.exists():
            raise ValueError(f"Missing preparation output: {path}")
    if load_csv(ENERGY_AUDIT):
        raise ValueError("Energy audit has unresolved observations")
    reports = json.loads(IND_AUDIT.read_text(encoding="utf-8"))["families"]
    for name in INDICATORS:
        info = reports.get(name)
        if not info or not info["ready_for_integration"]:
            raise ValueError(f"Indicator not ready: {name}")
    return reports


def save_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def prepare():
    validate_reports()
    energy = load_csv(ENERGY_FILE)
    indicators = {name: load_csv(IND_DIR / f"{name}.csv") for name in INDICATORS}
    scenario = load_csv(SENS_FILE)
    campus = build_campus(energy, indicators)
    upv = build_upv(campus, scenario)
    campus_out = OUTPUT / "dataset_anual_campus.csv"
    upv_out = OUTPUT / "dataset_maestro_upv_anual.csv"
    save_csv(campus_out, campus, CAMPUS_FIELDS)
    save_csv(upv_out, upv, UPV_FIELDS)
    coverage = {name: sum(row[name] != "" for row in campus) for name in INDICATORS}
    report = {
        "policy": "Strategy A, no imputation or source alteration",
        "campus_rows": len(campus), "upv_year_rows": len(upv),
        "comparative_years": [row["anio"] for row in upv if row["comparacion_comun"]],
        "indicator_observation_count": coverage,
        "notes": [
            "UPV annual table contains energy and both enrollment alignment scenarios only.",
            "Campus annual table contains campus ratios without UPV-wide averaging.",
            "Blank fields denote missing observations; recorded zero is retained as 0.",
            "Rows are derived from the previously prepared and audited intermediate tables.",
        ],
    }
    CONTROL.parent.mkdir(parents=True, exist_ok=True)
    CONTROL.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                       encoding="utf-8")
    print(f"Campus annual rows: {len(campus)}")
    print(f"UPV annual rows: {len(upv)}")
    print(f"Comparable years: {report['comparative_years']}")
    print(f"Indicator coverage: {coverage}")
    print(f"Outputs: {campus_out.relative_to(ROOT)}, {upv_out.relative_to(ROOT)}")
    return report


if __name__ == "__main__":
    prepare()
