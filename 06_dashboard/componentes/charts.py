"""Plotly figures: one trace per selected source series."""
import pandas as pd
import plotly.graph_objects as go

from data import CAMPUSES, CAMPUS_LABEL, MONTHS, YEARS, monthly_dates

COLORS = {"VERA": "#087852", "GANDIA": "#235f87", "ALCOI": "#a84e20", "UPV": "#087852"}


def figure(data, field, unit, *, x="anio", bars=False, height=355):
    fig = go.Figure()
    for campus in CAMPUSES if "campus" in data else ("UPV",):
        series = data.loc[data["campus"].eq(campus)] if "campus" in data else data
        if not series[field].notna().any():
            continue
        series = series.sort_values(["anio", "mes"] if "mes" in series else [x])
        name = CAMPUS_LABEL.get(campus, campus)
        if x in ("fecha", "mes"):
            labels = [f"{MONTHS[month - 1].capitalize()} {year}"
                      for year, month in zip(series["anio"], series["mes"])]
            horizontal = (monthly_dates(series).tolist() if x == "fecha"
                          else [MONTHS[m - 1][:3].capitalize() for m in series["mes"]])
        else:
            horizontal = labels = series[x].tolist()
        # Keep null points in the trace so that a line never bridges an observed gap.
        values = [None if pd.isna(value) else value for value in series[field]]
        hover_format = ",.0f" if unit in ("kWh", "matrículas") else ",.5~f"
        opts = dict(x=horizontal, y=values, name=name, customdata=labels,
                    hovertemplate=f"<b>%{{customdata}}</b><br>{name}: %{{y:{hover_format}}} {unit}<extra></extra>")
        if bars:
            fig.add_bar(**opts, marker_color=COLORS[campus])
        else:
            fig.add_scatter(**opts, mode="lines" if x == "fecha" and len(series) > 24 else "lines+markers",
                            line=dict(color=COLORS[campus], width=2.6),
                            marker=dict(size=6), connectgaps=False)
    axis = {"fecha": "Fecha", "mes": "Mes", "anio": "Año natural", "curso_inicio": "Curso académico"}
    fig.update_layout(
        template="plotly_white", height=height, margin=dict(l=10, r=16, t=20, b=15),
        paper_bgcolor="#ffffff", plot_bgcolor="#ffffff", separators=",.",
        font=dict(family="Segoe UI, Arial, sans-serif", size=13, color="#203a33"),
        hoverlabel=dict(bgcolor="#15382e", font_color="#ffffff"),
        showlegend=len(fig.data) > 1, legend=dict(orientation="h", y=1.06, x=0),
        hovermode="closest", barmode="group",
    )
    fig.update_xaxes(title=axis[x], showgrid=False, automargin=True)
    fig.update_yaxes(title=unit, gridcolor="#e7eeea", zerolinecolor="#d7e3dd",
                     tickformat=",.0f" if unit in ("kWh", "matrículas") else ",.2f",
                     automargin=True, rangemode="tozero" if bars else "normal")
    if x == "anio":
        step = 1 if data["anio"].nunique() <= 5 else 2
        fig.update_xaxes(dtick=step, tick0=YEARS[0], tickformat="d")
    elif x == "fecha":
        fig.update_xaxes(tickformat="%Y")
    return fig
