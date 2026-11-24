"""SCRUM-58: reproducible comparison of absolute vs normalized UPV energy.

Input: academically aligned September–August master from SCRUM-47.
No causal claims or unique-student interpretations.
Run: python 04_codigo/indicadores/analyze_absolute_normalized.py
"""
from __future__ import annotations
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "03_datos_procesados/integracion/dataset_upv_por_curso_academico.csv"
TABLE = ROOT / "05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv"
REPORT = ROOT / "05_resultados/analisis/SCRUM-58_comparacion_absoluta_normalizada.md"
COLUMNS = ("curso_academico", "energia_upv_kwh", "energia_upv_gwh", "matriculas",
           "kwh_por_matricula", "indice_energia_base_100", "indice_matriculas_base_100",
           "indice_kwh_por_matricula_base_100", "variacion_energia_anual_pct",
           "variacion_matriculas_anual_pct", "variacion_kwh_por_matricula_anual_pct")


def as_decimal(value):
    try:
        result = Decimal(str(value))
    except (InvalidOperation, TypeError) as exc:
        raise ValueError(f"Invalid numeric value: {value!r}") from exc
    if not result.is_finite() or result <= 0:
        raise ValueError(f"Expected a positive finite value: {value!r}")
    return result


def course_start(course):
    import re
    match = re.fullmatch(r"(20\d{2})-(\d{2})", course)
    if not match or (int(match.group(1)) + 1) % 100 != int(match.group(2)):
        raise ValueError(f"Invalid academic year: {course!r}")
    return int(match.group(1))


def percent_change(current, prior):
    return (current / prior - 1) * 100


def format_num(value, places=2):
    unit = Decimal(1).scaleb(-places)
    return str(value.quantize(unit, rounding=ROUND_HALF_UP))


def analyze(raw):
    """Validate input and return exact Decimal values for audit/reporting."""
    if len(raw) < 2:
        raise ValueError("Need at least two academic years")
    records = []
    previous_course = None
    for source in raw:
        course = str(source["curso_academico"])
        year = course_start(course)
        if previous_course is not None and year != previous_course + 1:
            raise ValueError("Academic courses must be unique and consecutive")
        previous_course = year
        if str(source["criterio_temporal"]) != "septiembre-agosto":
            raise ValueError("Unexpected temporal alignment")
        if int(source["meses_energia"]) != 12:
            raise ValueError(f"Not 12 months: {course}")
        energy = as_decimal(source["energia_upv_kwh"])
        enrollments = as_decimal(source["matriculas"])
        if enrollments != enrollments.to_integral_value():
            raise ValueError("Matriculas must be integers")
        kpi = energy / enrollments
        stored = as_decimal(source["kwh_por_matricula"])
        if abs(stored - kpi) > Decimal("0.000001"):
            raise ValueError(f"Stored KPI does not match numerator/denominator: {course}")
        records.append({"course": course, "energy": energy, "enroll": enrollments, "kpi": kpi})

    first = records[0]
    output = []
    for index, item in enumerate(records):
        prior = records[index - 1] if index else None
        output.append({
            "curso_academico": item["course"],
            "energia_upv_kwh": format_num(item["energy"], 1),
            "energia_upv_gwh": format_num(item["energy"] / Decimal(1000000), 3),
            "matriculas": int(item["enroll"]),
            "kwh_por_matricula": format_num(item["kpi"]),
            "indice_energia_base_100": format_num(item["energy"] / first["energy"] * 100),
            "indice_matriculas_base_100": format_num(item["enroll"] / first["enroll"] * 100),
            "indice_kwh_por_matricula_base_100": format_num(item["kpi"] / first["kpi"] * 100),
            "variacion_energia_anual_pct": format_num(percent_change(item["energy"], prior["energy"])) if prior else "",
            "variacion_matriculas_anual_pct": format_num(percent_change(item["enroll"], prior["enroll"])) if prior else "",
            "variacion_kwh_por_matricula_anual_pct": format_num(percent_change(item["kpi"], prior["kpi"])) if prior else "",
        })
    return records, output


def build_report(records, table_rows):
    first, last = records[0], records[-1]
    differences = [
        percent_change(last[field], first[field])
        for field in ("energy", "enroll", "kpi")
    ]
    focus = records[4] if len(records) > 4 else None
    focus_line = (
        f"El curso {focus['course']} presenta un descenso del consumo respecto al curso "
        f"anterior, pero el conjunto de datos no demuestra su causa."
        if focus and focus["energy"] < records[3]["energy"] else
        "La evolución no es uniforme entre cursos."
    )
    return f"""# SCRUM-58 — Comparación de consumo energético absoluto y normalizado

## Pregunta de análisis
¿Cómo cambió el consumo energético UPV de septiembre a agosto, y cómo cambia la lectura al normalizar por matrículas?

## Método
- Fuente: \`dataset_upv_por_curso_academico.csv\` (10 cursos, {first['course']}–{last['course']}).
- Consumo absoluto: suma de 12 meses de energía UPV, expresada en kWh/GWh.
- Indicador normalizado: \`kWh/matrícula = energía UPV del curso / suma de matrículas oficiales del curso\`.
- Para comparar magnitudes con unidades distintas usamos índices \`base {first['course']} = 100\`; los cambios anuales se calculan respecto al curso anterior.
- La tabla reproducible está en \`05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv\`.

## Resultados comprobables
| Variable | {first['course']} | {last['course']} | Cambio |
| --- | ---: | ---: | ---: |
| Consumo absoluto (GWh) | {format_num(first['energy'] / Decimal(1000000), 3)} | {format_num(last['energy'] / Decimal(1000000), 3)} | {format_num(differences[0])}% |
| Matrículas | {int(first['enroll'])} | {int(last['enroll'])} | {format_num(differences[1])}% |
| kWh por matrícula | {format_num(first['kpi'])} | {format_num(last['kpi'])} | {format_num(differences[2])}% |

## Interpretación descriptiva
Entre el primer y el último curso, el consumo absoluto aumenta {format_num(differences[0])}%, mientras que las matrículas aumentan {format_num(differences[1])}%. El cociente kWh/matrícula disminuye {format_num(abs(differences[2]))}%. Esto significa que **el consumo por registro de matrícula crece menos que la actividad medida por matrículas**; no prueba por sí solo una mejora causal de eficiencia energética.

{focus_line} Es necesario analizar separadamente las circunstancias de cada periodo, especialmente 2019-20 y los años posteriores.

## Limitaciones y siguientes pasos
1. **Matrículas no son estudiantes únicos**; pueden existir varias matrículas por persona y la cobertura no equivale a ocupación física del campus.
2. El periodo de consumo **septiembre–agosto** es una convención metodológica del Sprint 2; debe contrastarse con los cursos históricos y el periodo de referencia de matrícula.
3. Se mide el consumo UPV global, **no kWh por campus**. No se asignan matrículas a campus a partir de \`CENTRO\`.
4. La variación puede depender de superficie, horarios, climatología, actividades presenciales y otros factores no controlados; **no se atribuye causalidad**.
5. La comparación es de energía y matrículas; **no incluye emisiones**, que requieren fuentes y unidades compatibles (SCRUM-60).
6. El dashboard (SCRUM-79) debe mostrar unidades, periodo, procedencia, limitaciones y permitir alternar absoluto/normalizado.
"""
def prepare():
    with SOURCE.open(encoding="utf-8-sig", newline="") as stream:
        raw = list(csv.DictReader(stream))
    records, table_rows = analyze(raw)
    TABLE.parent.mkdir(parents=True, exist_ok=True)
    with TABLE.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(table_rows)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(build_report(records, table_rows), encoding="utf-8")
    print(f"Saved: {TABLE.relative_to(ROOT)} and {REPORT.relative_to(ROOT)}")
    return records, table_rows


if __name__ == "__main__":
    prepare()
