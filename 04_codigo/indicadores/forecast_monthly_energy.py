"""SCRUM-70: simple calendar-month UPV energy forecast with rolling annual holdouts.

Two baseline models:
- seasonal naive (month m predicts last year's same month);
- rolling 12-month mean (constant for each 12-month test block).
No in-sample evaluation, random train/test split, future actuals or causal claims.
Run: python 04_codigo/indicadores/forecast_monthly_energy.py
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "03_datos_procesados/integracion/energia_mensual_upv_normalizada.csv"
BACKTEST = ROOT / "05_resultados/tablas/SCRUM-70_backtest_2022_2025.csv"
SCORES = ROOT / "05_resultados/tablas/SCRUM-70_metricas_modelos.csv"
FORECAST = ROOT / "05_resultados/tablas/SCRUM-70_prevision_mensual_2026.csv"
CHART = ROOT / "05_resultados/graficos/SCRUM-70_prevision_2026.svg"


def load(rows):
    by_month = {}
    for row in rows:
        try:
            year = int(row["anio"])
            month = int(row["mes"])
            value = float(row["energia_kwh"])
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError("Invalid source data") from error
        if not (2015 <= year <= 2025 and 1 <= month <= 12):
            raise ValueError("Unexpected calendar month")
        if not math.isfinite(value) or value <= 0 or value != int(value):
            raise ValueError("Invalid energy measurement")
        key = (year, month)
        if key in by_month:
            raise ValueError("Duplicate calendar month")
        by_month[key] = int(value)
    expected={(year,month) for year in range(2015,2026) for month in range(1,13)}
    if set(by_month)!=expected:
        raise ValueError("Missing or unexpected monthly observations")
    return by_month


def predict_from_history(history, year, model):
    # At origin December of year-1, all test months of 'year' remain unobserved.
    if any((y,m) not in history for y in range(year-1,year) for m in range(1,13)):
        raise ValueError("Missing previous year")
    if any(y >= year for y,m in history):
        raise ValueError("Data leakage: future observations supplied to model")
    previous=[history[year-1,m] for m in range(1,13)]
    if model=="estacional_ingenua":
        return previous
    if model=="media_ultimos_12":
        mean=sum(previous)/12
        return [mean]*12
    raise ValueError("Unknown model")


def evaluate(series, years=range(2022,2026)):
    details=[]
    for year in years:
        previous={k:v for k,v in series.items() if k[0]<year}
        for model in ("estacional_ingenua","media_ultimos_12"):
            predicted=predict_from_history(previous,year,model)
            for month,p in enumerate(predicted,1):
                observed=series.get((year,month))
                if observed is None:
                    raise ValueError("Missing holdout actual")
                details.append({"anio":year,"mes":month,"modelo":model,
                                "observado_kwh":observed,"predicho_kwh":p,
                                "error_absoluto_kwh":abs(p-observed)})
    scores=[]
    for model in ("estacional_ingenua","media_ultimos_12"):
        these=[r for r in details if r["modelo"]==model]
        if len(these)!=12*len(list(years)):
            raise ValueError("Incomplete backtest")
        error=sum(r["error_absoluto_kwh"] for r in these)
        total=sum(r["observado_kwh"] for r in these)
        scores.append({"modelo":model,"meses_evaluados":len(these),
                       "mae_kwh":error/len(these),
                       "wape_pct":100*error/total})
    return details,scores


def forecast_2026(series):
    history={(y,m):value for (y,m),value in series.items() if y<=2025}
    output=predict_from_history(history,2026,"estacional_ingenua")
    return [{"anio":2026,"mes":month,"prevision_kwh":int(value),
             "modelo":"estacional_ingenua","observado":""}
            for month,value in enumerate(output,1)]


def chart_svg(forecast):
    width,height=850,430
    coords=[(65+(i-1)*60,355-r["prevision_kwh"]/6000000*280) for i,r in enumerate(forecast,1)]
    points=" ".join(f"{x:.1f},{y:.1f}" for x,y in coords)
    body=[
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Previsión indicativa de energía UPV mensual 2026 basada en meses equivalentes de 2025">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<text x="60" y="30" font-size="21" font-family="sans-serif">Previsión exploratoria UPV 2026 — modelo estacional ingenuo</text>',
        '<text x="60" y="53" font-size="13" font-family="sans-serif">Sin datos reales de 2026; cada mes replica el de 2025.</text>',
        '<path d="M65 75 V355 H795" stroke="#424242" stroke-width="2" fill="none"/>',
        f'<polyline points="{points}" stroke="#176c6f" stroke-width="3" fill="none"/>',
        '<text x="420" y="412" text-anchor="middle" font-family="sans-serif">Mes (enero–diciembre 2026)</text>',
    ]
    for i,(x,y) in enumerate(coords,1):
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#176c6f"/>')
        body.append(f'<text x="{x:.1f}" y="378" text-anchor="middle" font-size="12" font-family="sans-serif">{i}</text>')
    return "\n".join(body+["</svg>"])+"\n"


def write(path,headers,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",encoding="utf-8-sig",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def prepare():
    with SOURCE.open(encoding="utf-8-sig",newline="") as stream:
        series=load(list(csv.DictReader(stream)))
    details,score=evaluate(series)
    future=forecast_2026(series)
    write(BACKTEST,("anio","mes","modelo","observado_kwh","predicho_kwh","error_absoluto_kwh"),
          [{**r,"predicho_kwh":f'{r["predicho_kwh"]:.2f}',
            "error_absoluto_kwh":f'{r["error_absoluto_kwh"]:.2f}'} for r in details])
    write(SCORES,("modelo","meses_evaluados","mae_kwh","wape_pct"),
          [{**r,"mae_kwh":f'{r["mae_kwh"]:.2f}',"wape_pct":f'{r["wape_pct"]:.2f}'} for r in score])
    write(FORECAST,("anio","mes","prevision_kwh","modelo","observado"),future)
    CHART.parent.mkdir(parents=True,exist_ok=True)
    CHART.write_text(chart_svg(future),encoding="utf-8")
    print("SCRUM-70 backtests:",score)
    print("2026 provisional total (kWh):",sum(r["prevision_kwh"] for r in future))


if __name__=="__main__":
    prepare()
