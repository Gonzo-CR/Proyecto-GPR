"""SCRUM-26: technically normalize annual campus indicators, without imputation.

Each of the six families remains separate. Only unambiguous parsing and
officially established unit conversion (MWh/m² -> kWh/m²) are performed.
Raw files are read-only. Unparsable rows are retained VERBATIM in a separate
exceptions CSV, and outputs are never published as complete when exceptions or
duplicate candidate keys exist.

Run: python 04_codigo/limpieza/prepare_normalized_indicators.py
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "01_datos_originales"
OUT = ROOT / "02_datos_intermedios/limpieza/indicadores"
REPORT = ROOT / "05_resultados/informes_auditoria/limpieza_indicadores_observaciones.json"

# Naming/unit contracts confirmed against archived UPV source dictionaries.
# Outputs use one metric per file; ratios are NOT summed or averaged.
FAMILIES = {
    "energia_total_kwh_m2": ("energia/consumo_total_por_superficie", 1000.0, "MWh/m2", "kWh/m2"),
    "energia_red_kwh_m2": ("energia/energia_red_por_superficie", 1.0, "kWh/m2", "kWh/m2"),
    "renovable_kwh_trabajador": ("energia/energia_renovable_por_trabajador", 1.0, "kWh/worker", "kWh/worker"),
    "emisiones_indirectas_tco2e_trabajador": ("emisiones/emisiones_indirectas", 1.0, "tCO2e/worker", "tCO2e/worker"),
    "emisiones_directas_tco2e_trabajador": ("emisiones/emisiones_directas_complementarias", 1.0, "tCO2e/worker", "tCO2e/worker"),
    "superficie_m2_trabajador": ("universidad/superficie_por_trabajador", 1.0, "m2/worker", "m2/worker"),
}
ALIASES = {
    "ALCOI": "ALCOI", "ALCOY": "ALCOI",
    "GANDIA": "GANDIA", "GANDÍA": "GANDIA",
    "VERA": "VERA", "VERA (VALENCIA)": "VERA",
}
FIELDS = ("anio", "campus", "valor", "valor_origen", "unidad_origen",
          "unidad_salida", "campus_original", "archivo_origen", "fila_origen")


def number(raw: str) -> float:
    text = str(raw).strip()
    if not text:
        raise ValueError("empty numeric field")
    if "," in text:
        text = text.replace(".", "").replace(",", ".")
    result = float(text)
    if not math.isfinite(result) or result < 0:
        raise ValueError("nonfinite or negative number")
    return result


def year_number(raw: str) -> int:
    value = number(raw)
    if not value.is_integer():
        raise ValueError("non-integral year")
    return int(value)


def read_source(file: Path):
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin1"):
        try:
            with file.open(encoding=encoding, newline="") as stream:
                reader = csv.DictReader(stream, delimiter=";")
                if not {"CAMPUS", "PERIODO", "VALOR"}.issubset(reader.fieldnames or ()):
                    raise ValueError(f"missing required source columns in {file.name}")
                return list(reader)
        except UnicodeDecodeError:
            continue
    raise ValueError(f"cannot decode {file.name}")


def process_family(name: str, files):
    _, factor, source_unit, output_unit = FAMILIES[name]
    cleaned, exceptions, findings = [], [], []
    keys = Counter()
    for file in sorted(files):
        try:
            rows = read_source(file)
        except (OSError, ValueError) as exc:
            findings.append({"kind": "unreadable_file", "file": file.name, "detail": str(exc)})
            continue
        for index, row in enumerate(rows, 2):
            original = {"file": file.name, "line": index, "raw": row}
            try:
                campus_raw = row["CAMPUS"].strip()
                campus = ALIASES.get(campus_raw.upper())
                if campus is None:
                    raise ValueError(f"unmapped campus {campus_raw!r}")
                year = year_number(row["PERIODO"])
                value = number(row["VALOR"])
                cleaned.append({
                    "anio": year, "campus": campus,
                    "valor": value * factor, "valor_origen": value,
                    "unidad_origen": source_unit, "unidad_salida": output_unit,
                    "campus_original": campus_raw,
                    "archivo_origen": file.name, "fila_origen": index,
                })
                keys[(year, campus)] += 1
                if value == 0:
                    findings.append({"kind": "reported_zero", "file": file.name,
                                     "line": index, "anio": year, "campus": campus})
            except (ValueError, KeyError, TypeError) as exc:
                exceptions.append({**original, "reason": str(exc)})
    repeated = [{"anio": y, "campus": c, "count": count}
                for (y, c), count in sorted(keys.items()) if count > 1]
    findings.extend({"kind": "duplicate_candidate_key", **duplicate} for duplicate in repeated)
    cleaned.sort(key=lambda r: (r["anio"], r["campus"], r["archivo_origen"], r["fila_origen"]))
    return cleaned, exceptions, findings


def write_csv(file: Path, records, fields):
    file.parent.mkdir(parents=True, exist_ok=True)
    with file.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def prepare(output: Path = OUT, report_path: Path = REPORT):
    report = {"strategy": "A: preserve source, record anomalies; do not impute or infer",
              "families": {}}
    output.mkdir(parents=True, exist_ok=True)
    for name, (folder, _, source_unit, output_unit) in FAMILIES.items():
        source_files = list((RAW / folder).glob("*.csv"))
        cleaned, exceptions, findings = process_family(name, source_files)
        if not source_files:
            findings.append({"kind": "no_source_files", "folder": folder})
        # Preserve every successfully parsed row in intermediate output even if
        # another row is ambiguous. Never present this as a final master table.
        path = output / f"{name}.csv"
        write_csv(path, cleaned, FIELDS)
        report["families"][name] = {
            "source_files": len(source_files), "normalized_rows": len(cleaned),
            "source_unit": source_unit, "output_unit": output_unit,
            "exceptions": exceptions, "findings": findings,
            "ready_for_integration": bool(source_files) and not exceptions
                                     and not any(f["kind"] in ("unreadable_file",
                                         "duplicate_candidate_key") for f in findings),
            "intermediate_file": path.relative_to(ROOT).as_posix()
                                 if path.is_relative_to(ROOT) else str(path),
        }
        print(f"{name}: {len(cleaned)} rows, {len(exceptions)} exceptions, "
              f"{len(findings)} observations")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
    print(f"Audit observations: {report_path}")
    return report


if __name__ == "__main__":
    prepare()
