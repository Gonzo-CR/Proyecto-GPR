"""SCRUM-26: parse enrollment records without mapping years or campuses.

Preserves every original enrollment row (including repeated candidate keys).
No academic-year/calendar-year conversion, deduplication or student headcount.
Run: python 04_codigo/limpieza/prepare_students.py
"""
from __future__ import annotations

import csv
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "01_datos_originales/universidad/alumnos_matriculados"
OUTPUT = ROOT / "02_datos_intermedios/limpieza/alumnos_matriculados_normalizados.csv"
REPORT = ROOT / "05_resultados/informes_auditoria/limpieza_alumnos_observaciones.json"
COLUMNS = ("curso_academico", "cod_ruct", "titulacion", "centro",
           "matriculas", "archivo_origen", "fila_origen")
REQUIRED = {"CURSO", "COD_RUCT", "TITULACION", "CENTRO",
            "NUMERO_ALUMNOS_MATRICULADOS"}


def read_source(path: Path):
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin1"):
        try:
            with path.open("r", newline="", encoding=encoding) as handle:
                reader = csv.DictReader(handle, delimiter=";")
                if not REQUIRED.issubset(reader.fieldnames or ()):
                    raise ValueError(f"missing columns: {sorted(REQUIRED - set(reader.fieldnames or []))}")
                return list(reader)
        except UnicodeDecodeError:
            continue
    raise ValueError(f"cannot decode {path.name}")


def parse_count(raw: str) -> int:
    value = str(raw).strip()
    if not value:
        raise ValueError("blank enrolment count")
    if "," in value:
        value = value.replace(".", "").replace(",", ".")
    number = float(value)
    if not math.isfinite(number) or number < 0 or not number.is_integer():
        raise ValueError(f"invalid enrolment count: {raw!r}")
    return int(number)


def parse_records(files):
    rows, exceptions, observations = [], [], []
    counts = Counter()
    for path in sorted(files):
        try:
            originals = read_source(path)
        except (OSError, ValueError) as exc:
            exceptions.append({"file": path.name, "issue": "source_unreadable", "detail": str(exc)})
            continue
        for line, original in enumerate(originals, 2):
            try:
                course = original["CURSO"].strip()
                if not re.fullmatch(r"20\d{2}[-/]\d{2}", course):
                    raise ValueError(f"unrecognized academic year: {course!r}")
                cod = original["COD_RUCT"].strip()
                title = original["TITULACION"].strip()
                centre = original["CENTRO"].strip()
                if not (cod and title and centre):
                    raise ValueError("missing degree code, title or centre")
                amount = parse_count(original["NUMERO_ALUMNOS_MATRICULADOS"])
                rows.append({
                    "curso_academico": course,
                    "cod_ruct": cod, "titulacion": title, "centro": centre,
                    "matriculas": amount, "archivo_origen": path.name, "fila_origen": line,
                })
                counts[(course, cod, centre)] += 1
                if amount == 0:
                    observations.append({"kind": "source_zero", "file": path.name,
                                         "line": line, "course": course})
            except (ValueError, KeyError, TypeError) as exc:
                exceptions.append({"file": path.name, "line": line,
                                   "issue": "row_unparseable", "detail": str(exc),
                                   "original_row": original})
    duplicates = [
        {"curso_academico": course, "cod_ruct": code,
         "centro": centre, "repeticiones": n}
        for (course, code, centre), n in sorted(counts.items()) if n > 1
    ]
    return rows, exceptions, observations, duplicates


def prepare(output: Path = OUTPUT, report_path: Path = REPORT):
    files = sorted(SOURCE.glob("*.csv"))
    rows, exceptions, observations, duplicates = parse_records(files)
    if not files:
        exceptions.append({"issue": "no_source_files", "folder": str(SOURCE)})
    # The cleaned table is a row-level intermediate, NEVER a unique-student count.
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    result = {
        "policy": "A - retain source values and document anomalous records",
        "source_files": len(files), "normalized_rows": len(rows),
        "exceptions": exceptions, "observations": observations,
        "duplicate_candidate_keys": duplicates,
        "ready_for_row_level_review": bool(files) and not exceptions,
        "notes": [
            "Academic course retained as CURSO; not aligned to calendar years.",
            "COD_RUCT kept as text to preserve identifier semantics.",
            "No campus is assigned based on CENTRO.",
            "Counts represent course/degree enrollments, not verified unique persons.",
            "Repeated candidate keys are retained, not removed or silently merged.",
        ],
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")
    print(f"Student source files: {len(files)}")
    print(f"Student normalized rows: {len(rows)}")
    print(f"Technical exceptions: {len(exceptions)}")
    print(f"Candidate-key repetitions: {len(duplicates)}")
    print(f"Audit report: {report_path}")
    return result


if __name__ == "__main__":
    prepare()
