"""SCRUM-26: prepare campus electricity/energy consumption without modifying raw CSV.

The source explicitly reports kWh. Output retains source file and row number,
preserves all observations, and does not impute missing periods or map students.

Run: python 04_codigo/limpieza/prepare_energy_campus.py
"""
from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "01_datos_originales/energia/consumo_mensual_campus"
ANNUAL_SOURCE = ROOT / "01_datos_originales/energia/consumo_anual_campus"
OUTPUT = ROOT / "02_datos_intermedios/limpieza"
AUDIT = ROOT / "05_resultados/informes_auditoria"

# These aliases denote the same campus; unknown names are never guessed.
CAMPUS_NAMES = {
    "ALCOI": "ALCOI", "ALCOY": "ALCOI",
    "GANDIA": "GANDIA", "GANDÍA": "GANDIA",
    "VERA": "VERA", "VERA (VALENCIA)": "VERA",
}


def parse_number(value: str) -> float:
    text = str(value).strip()
    if not text:
        raise ValueError("blank number")
    if "," in text:
        text = text.replace(".", "").replace(",", ".")
    number = float(text)
    if not 0 <= number < float("inf"):
        raise ValueError("negative or nonfinite measurement")
    return number


def parse_int(value: str) -> int:
    number = parse_number(value)
    if not number.is_integer():
        raise ValueError(f"not an integer: {value!r}")
    return int(number)


def read_rows(path: Path):
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin1"):
        try:
            with path.open(encoding=encoding, newline="") as stream:
                return list(csv.DictReader(stream, delimiter=";"))
        except UnicodeDecodeError:
            pass
    raise ValueError(f"Could not decode {path.name}")


def load_monthly(files):
    """Return every validly parsed source row, with provenance; log anomalies."""
    result, issues = [], []
    for path in sorted(files):
        try:
            rows = read_rows(path)
        except (OSError, ValueError) as exc:
            issues.append(f"{path.name}: {exc}")
            continue
        for line, row in enumerate(rows, start=2):
            try:
                year, month = parse_int(row["PERIODO"]), parse_int(row["MES"])
                if not 1 <= month <= 12:
                    raise ValueError("month outside 1..12")
                original_campus = row["CAMPUS"].strip()
                campus = CAMPUS_NAMES.get(original_campus.upper())
                if campus is None:
                    # Do not discard or silently map an unknown campus.
                    issues.append(f"{path.name}:{line}: unmapped campus {original_campus!r}")
                    campus = original_campus
                value = parse_number(row["VALOR"])
                result.append({
                    "anio": year, "mes": month, "campus": campus,
                    "energia_kwh": value, "campus_original": original_campus,
                    "archivo_origen": path.name, "fila_origen": line,
                })
            except (KeyError, ValueError, TypeError) as exc:
                issues.append(f"{path.name}:{line}: unparseable row: {exc}")
    return sorted(result, key=lambda r: (r["anio"], r["mes"], r["campus"])), issues


def summarise_monthly(records):
    """Do not aggregate if duplicate period/campus keys would inflate totals."""
    counts = Counter((r["anio"], r["mes"], r["campus"]) for r in records)
    repeated = [key for key, n in sorted(counts.items()) if n > 1]
    totals = defaultdict(float)
    for row in records:
        totals[(row["anio"], row["campus"])] += row["energia_kwh"]
    result = [{"anio": year, "campus": campus, "energia_kwh": value}
              for (year, campus), value in sorted(totals.items())]
    return result, repeated


def annual_reference(files):
    reference, issues = {}, []
    for path in sorted(files):
        for line, row in enumerate(read_rows(path), 2):
            try:
                year = parse_int(row["PERIODO"])
                campus = CAMPUS_NAMES.get(row["CAMPUS"].strip().upper())
                if not campus:
                    raise ValueError(f"unmapped campus {row['CAMPUS']!r}")
                key = (year, campus)
                if key in reference:
                    issues.append(f"{path.name}:{line}: duplicated annual source key {key}")
                reference[key] = parse_number(row["VALOR"])
            except (KeyError, ValueError, TypeError) as exc:
                issues.append(f"{path.name}:{line}: {exc}")
    return reference, issues


def compare_annual(annual, reference, tolerance=1e-6):
    findings = []
    observed = {(r["anio"], r["campus"]): r["energia_kwh"] for r in annual}
    for key in sorted(set(observed) | set(reference)):
        calculated, original = observed.get(key), reference.get(key)
        if calculated is None or original is None or abs(calculated - original) > tolerance:
            findings.append({
                "anio": key[0], "campus": key[1],
                "suma_mensual_kwh": calculated, "valor_anual_origen_kwh": original,
            })
    return findings


def write_csv(path: Path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def prepare():
    monthly, issues = load_monthly(SOURCE.glob("*.csv"))
    annual, duplicates = summarise_monthly(monthly)
    reference, ref_issues = annual_reference(ANNUAL_SOURCE.glob("*.csv"))
    findings = compare_annual(annual, reference)
    # Preserve parsed monthly measurements even when warnings appear.
    write_csv(OUTPUT / "energia_mensual_campus_normalizada.csv", monthly,
              ("anio", "mes", "campus", "energia_kwh",
               "campus_original", "archivo_origen", "fila_origen"))
    # Annual aggregation is only safe if no input row or key was ambiguous.
    annual_ready = not (issues or duplicates or ref_issues or findings)
    if annual_ready:
        write_csv(OUTPUT / "energia_anual_campus_desde_meses.csv", annual,
                  ("anio", "campus", "energia_kwh"))
    else:
        (OUTPUT / "energia_anual_campus_desde_meses.csv").unlink(missing_ok=True)
    AUDIT.mkdir(parents=True, exist_ok=True)
    with (AUDIT / "limpieza_energia_campus_observaciones.csv").open(
        "w", encoding="utf-8-sig", newline=""
    ) as out:
        writer = csv.writer(out)
        writer.writerow(["tipo", "detalle"])
        for item in issues:
            writer.writerow(["fila_mensual", item])
        for item in duplicates:
            writer.writerow(["clave_mensual_repetida", str(item)])
        for item in ref_issues:
            writer.writerow(["fuente_anual", item])
        for item in findings:
            writer.writerow(["diferencia_anual", str(item)])
    print(f"Monthly campus rows exported: {len(monthly)}")
    print(f"Annual campus rows: {len(annual)} (output {'created' if annual_ready else 'withheld'})")
    print(f"Source reconciliation discrepancies: {len(findings)}")
    print(f"Structural observations: {len(issues) + len(duplicates) + len(ref_issues)}")
    return monthly, annual, findings, issues, duplicates, ref_issues


if __name__ == "__main__":
    prepare()
