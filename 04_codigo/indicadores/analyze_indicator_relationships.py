"""SCRUM-65: descriptive Pearson correlation and simple OLS on academic-year records.
Does not correlate energy with the ratio energy/matricula (shared numerator).
No calendar-year joins, emissions, significance or causal attribution.
Run: python 04_codigo/indicadores/analyze_indicator_relationships.py
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "03_datos_procesados/integracion/dataset_upv_por_curso_academico.csv"
POINTS = ROOT / "05_resultados/tablas/SCRUM-65_series_comparables.csv"
METRICS = ROOT / "05_resultados/tablas/SCRUM-65_correlacion_regresion.csv"
CHART = ROOT / "05_resultados/graficos/SCRUM-65_matriculas_energia.svg"
POINT_FIELDS = ("curso_academico", "matriculas", "energia_upv_gwh",
                "delta_matriculas", "delta_energia_upv_gwh")
METRIC_FIELDS = ("comparacion", "n", "pearson_r", "regresion_pendiente_gwh_por_matricula",
                 "regresion_intercepto_gwh", "r_cuadrado")


def load(rows):
    if len(rows) < 3:
        raise ValueError("Insufficient academic courses")
    output = []
    for i, row in enumerate(rows):
        course = row["curso_academico"]
        try:
            year = int(course[:4])
            expected = f"{year}-{str(year + 1)[-2:]}"
            if course != expected or year != 2015 + i:
                raise ValueError("Academic courses must be consecutive from 2015-16")
            if row["criterio_temporal"] != "septiembre-agosto" or int(row["meses_energia"]) != 12:
                raise ValueError("Academic series must be September-August with 12 months")
            energy = float(row["energia_upv_kwh"])
            enrollment = float(row["matriculas"])
            ratio = float(row["kwh_por_matricula"])
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError("Invalid academic-year record") from error
        if not (math.isfinite(energy) and math.isfinite(enrollment) and math.isfinite(ratio)):
            raise ValueError("Nonfinite data")
        if energy <= 0 or enrollment <= 0 or enrollment != int(enrollment):
            raise ValueError("Invalid annual energy or enrollment count")
        if not math.isclose(energy / enrollment, ratio, rel_tol=1e-8):
            raise ValueError("Unverified normalized metric")
        output.append({"course": course, "energy": energy / 1e6, "enroll": int(enrollment)})
    return output


def relation(x, y):
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("Need equal-length paired series with 3+ points")
    n = len(x)
    mean_x, mean_y = sum(x)/n, sum(y)/n
    xx = sum((v-mean_x)**2 for v in x)
    yy = sum((v-mean_y)**2 for v in y)
    if xx <= 0 or yy <= 0:
        raise ValueError("Cannot correlate constant series")
    xy = sum((a-mean_x)*(b-mean_y) for a,b in zip(x,y))
    slope = xy/xx
    intercept = mean_y-slope*mean_x
    r = xy / math.sqrt(xx*yy)
    return {"n": n, "r": r, "slope": slope, "intercept": intercept, "r2": r*r}


def analyze(rows):
    data = load(rows)
    energy = [r["energy"] for r in data]
    enroll = [r["enroll"] for r in data]
    delta_energy = [energy[i] - energy[i-1] for i in range(1,len(data))]
    delta_enroll = [enroll[i] - enroll[i-1] for i in range(1,len(data))]
    return data, relation(enroll, energy), relation(delta_enroll, delta_energy)


def svg_chart(data, model):
    # Pure-Python SVG generation: a descriptive scatterplot, not a confidence band.
    width, height = 800, 490
    left, top, right, bottom = 85, 55, 45, 70
    xlo, xhi = min(d["enroll"] for d in data)-800, max(d["enroll"] for d in data)+800
    ylo, yhi = min(d["energy"] for d in data)-2, max(d["energy"] for d in data)+2
    xp = lambda v: left + (v-xlo)/(xhi-xlo)*(width-left-right)
    yp = lambda v: height-bottom-(v-ylo)/(yhi-ylo)*(height-top-bottom)
    a, b = model["intercept"], model["slope"]
    pieces = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Dispersión entre matrículas y consumo energético por curso académico, con recta de regresión descriptiva">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<text x="85" y="30" font-size="21" font-family="sans-serif">Matrículas y consumo UPV por curso académico</text>',
        f'<path d="M {left} {top} V {height-bottom} H {width-right}" fill="none" stroke="#424242" stroke-width="2"/>',
        f'<line x1="{xp(xlo):.1f}" y1="{yp(a+b*xlo):.1f}" x2="{xp(xhi):.1f}" y2="{yp(a+b*xhi):.1f}" stroke="#b65d36" stroke-width="2"/>',
        f'<text x="{width/2}" y="{height-18}" font-family="sans-serif" text-anchor="middle" font-size="16">Registros de matrícula (no estudiantes únicos)</text>',
        f'<text x="18" y="{height/2}" transform="rotate(-90 18 {height/2})" text-anchor="middle" font-family="sans-serif" font-size="16">Consumo energético UPV (GWh)</text>',
    ]
    for row in data:
        x,y=xp(row["enroll"]),yp(row["energy"])
        pieces.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#176c6f"/>')
        pieces.append(f'<title>{row["course"]}: {row["enroll"]} matrículas; {row["energy"]:.2f} GWh</title>')
    pieces.append('</svg>')
    return "\n".join(pieces) + "\n"


def prepare():
    with SOURCE.open(encoding="utf-8-sig", newline="") as stream:
        data, level, difference = analyze(list(csv.DictReader(stream)))
    POINTS.parent.mkdir(parents=True, exist_ok=True)
    with POINTS.open("w", encoding="utf-8-sig", newline="") as stream:
        writer=csv.DictWriter(stream, fieldnames=POINT_FIELDS)
        writer.writeheader()
        for i, row in enumerate(data):
            writer.writerow({
                "curso_academico":row["course"], "matriculas":row["enroll"],
                "energia_upv_gwh":f'{row["energy"]:.6f}',
                "delta_matriculas":str(row["enroll"]-data[i-1]["enroll"]) if i else "",
                "delta_energia_upv_gwh":f'{row["energy"]-data[i-1]["energy"]:.6f}' if i else "",
            })
    with METRICS.open("w", encoding="utf-8-sig", newline="") as stream:
        writer=csv.DictWriter(stream, fieldnames=METRIC_FIELDS)
        writer.writeheader()
        for name, result in (("niveles_por_curso",level),("cambios_entre_cursos",difference)):
            writer.writerow({"comparacion":name,"n":result["n"],
                             "pearson_r":f'{result["r"]:.6f}',
                             "regresion_pendiente_gwh_por_matricula":f'{result["slope"]:.9f}',
                             "regresion_intercepto_gwh":f'{result["intercept"]:.6f}',
                             "r_cuadrado":f'{result["r2"]:.6f}'})
    CHART.parent.mkdir(parents=True, exist_ok=True)
    CHART.write_text(svg_chart(data, level), encoding="utf-8")
    print("SCRUM-65 results:", level, difference)


if __name__ == "__main__":
    prepare()
