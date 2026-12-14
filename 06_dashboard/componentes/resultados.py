"""Figures built directly from the validated Sprint 2 tables."""
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


from componentes.charts import COLORS

GREEN, BLUE, ORANGE = "#087852", "#235f87", "#a84e20"
MONTHS_ACADEMIC = ["Sep", "Oct", "Nov", "Dic", "Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago"]


def style(fig, x_title, unit, height=390):
    fig.update_layout(
        template="plotly_white", height=height, margin=dict(l=12, r=16, t=55, b=25),
        paper_bgcolor="#ffffff", plot_bgcolor="#ffffff", separators=",.",
        font=dict(family="Segoe UI, Arial, sans-serif", size=12, color="#203a33"),
        legend=dict(orientation="h", y=1.18, x=0, font_size=11),
        hoverlabel=dict(bgcolor="#15382e", font_color="white"), hovermode="closest",
    )
    fig.update_xaxes(title=x_title, showgrid=False, automargin=True)
    decimals = 0 if "registros" in unit else 3 if "GWh" in unit else 2
    fig.update_yaxes(title=unit, gridcolor="#e7eeea", automargin=True, tickformat=f",.{decimals}f")
    if "Matrículas" in x_title or "matrículas" in x_title:
        fig.update_xaxes(tickformat=",.0f")
    return fig


def course_figure(data, fields, unit, *, bars=False):
    """fields: (column, short legend) pairs; NaN remains an explicit gap."""
    fig = go.Figure()
    for (column, name), color in zip(fields, (GREEN, BLUE, ORANGE)):
        values = [None if pd.isna(v) else v for v in data[column]]
        decimals = 0 if "registros" in unit else 3 if unit == "GWh" else 2
        options = dict(x=data.curso_academico.tolist(), y=values, name=name,
                       hovertemplate=f"%{{x}}<br>{name}: %{{y:,.{decimals}f}} {unit}<extra></extra>")
        if bars:
            fig.add_bar(**options, marker_color=color)
        else:
            fig.add_scatter(**options, mode="lines+markers", line=dict(color=color, width=2.6),
                            connectgaps=False)
    style(fig, "Curso académico · septiembre–agosto", unit)
    if bars:
        fig.update_layout(barmode="group")
        fig.update_yaxes(rangemode="tozero")
    return fig


def variation_figure(data, fields, *, accumulated=False):
    """One aligned panel per indicator; direction has neutral, explicit semantics."""
    fig = make_subplots(rows=len(fields), cols=1, shared_xaxes=True,
                        subplot_titles=[label for _, label in fields], vertical_spacing=.14)
    for row, (field, label) in enumerate(fields, 1):
        values = [None if pd.isna(v) else v for v in data[field]]
        colors = [BLUE if v is not None and v > 0 else ORANGE if v is not None and v < 0 else "#687771" for v in values]
        references = [str(data.curso_academico.iloc[0]) if accumulated else
                      (str(data.curso_academico.iloc[i - 1]) if i else "Sin periodo anterior") for i in range(len(data))]
        fig.add_bar(x=data.curso_academico.tolist(), y=values, name=label,
                    marker_color=colors, showlegend=False, customdata=references,
                    hovertemplate=f"%{{x}} · {label}<br>%{{y:+,.2f}} %<br>Referencia: %{{customdata}}<extra></extra>",
                    row=row, col=1)
        fig.add_hline(y=0, line_color="#486359", line_width=1.2, row=row, col=1)
    style(fig, "Curso académico", "%", height=220 * len(fields))
    fig.update_yaxes(title_text="%", tickformat="+,.2f", zeroline=False)
    fig.update_xaxes(title_text=None, tickangle=-30, tickfont_size=11)
    fig.update_xaxes(title_text="Curso académico · septiembre–agosto", row=len(fields), col=1)
    fig.update_layout(margin=dict(l=12, r=16, t=35, b=35))
    fig.update_annotations(xanchor="left", x=0, font_size=13)
    return fig


def heatmap_figure(months):
    matrix = months.pivot(index="curso_academico", columns="orden_mes", values="energia_kwh")
    fig = go.Figure(go.Heatmap(
        x=MONTHS_ACADEMIC, y=matrix.index.tolist(), z=(matrix / 1e6).values.tolist(),
        customdata=matrix.values.tolist(), colorscale="Greens", colorbar=dict(title="GWh"),
        hovertemplate="%{y} · %{x}<br>%{customdata:,.0f} kWh<extra></extra>"))
    style(fig, "Mes del curso · septiembre a agosto", "Curso académico", height=460)
    fig.update_yaxes(autorange="reversed", type="category")
    return fig


def area_figure(data, field):
    fig = go.Figure()
    for campus in ("VERA", "GANDIA", "ALCOI"):
        selected = data.loc[data.campus.eq(campus)]
        if selected.empty:
            continue
        fig.add_scatter(x=selected.anio_natural.tolist(), y=selected[field].tolist(),
                        name=campus.title(), mode="lines+markers", connectgaps=False,
                        line=dict(color=COLORS[campus], width=2.6),
                        hovertemplate=f"{campus.title()} · %{{x}}<br>%{{y:,.2f}} kWh/m²<extra></extra>")
    style(fig, "Año natural · enero–diciembre", "kWh/m²")
    fig.update_xaxes(dtick=1, tickformat="d")
    return fig


def relationship_figure(series, stats, differences=False):
    xcol = "delta_matriculas" if differences else "matriculas"
    ycol = "delta_energia_upv_gwh" if differences else "energia_upv_gwh"
    data = series.dropna(subset=[xcol, ycol]).sort_values(xcol)
    fig = go.Figure(go.Scatter(
        x=data[xcol].tolist(), y=data[ycol].tolist(), mode="markers", name="Cursos observados",
        text=data.curso_academico.tolist(), marker=dict(color=GREEN, size=10),
        hovertemplate="%{text}<br>%{x:,.0f} matrículas<br>%{y:,.6f} GWh<extra></extra>"))
    x = [data[xcol].min(), data[xcol].max()]
    y = [stats.regresion_intercepto_gwh + stats.regresion_pendiente_gwh_por_matricula * v for v in x]
    fig.add_scatter(x=x, y=y, mode="lines", name="Recta descriptiva", line=dict(color=ORANGE, dash="dash"),
                    hovertemplate="Ajuste: %{y:,.6f} GWh<extra></extra>")
    return style(fig, "Cambio de matrículas (registros)" if differences else "Matrículas (registros)",
                 "Cambio de energía (GWh)" if differences else "Energía del curso (GWh)")


def forecast_figure(history, forecast):
    fig = go.Figure()
    dates = pd.to_datetime(dict(year=history.anio, month=history.mes, day=1))
    fig.add_scatter(x=dates.tolist(), y=(history.energia_kwh / 1e6).tolist(), mode="lines",
                    name="Observado 2015–2025", line=dict(color=GREEN),
                    customdata=history.energia_kwh.tolist(),
                    hovertemplate="%{x|%m/%Y}<br>%{customdata:,.0f} kWh observados<extra></extra>")
    dates = pd.to_datetime(dict(year=forecast.anio, month=forecast.mes, day=1))
    fig.add_scatter(x=dates.tolist(), y=(forecast.prevision_kwh / 1e6).tolist(), mode="lines+markers",
                    name="Previsión 2026", line=dict(color=ORANGE, dash="dash", width=3),
                    customdata=forecast.prevision_kwh.tolist(),
                    hovertemplate="%{x|%m/%Y}<br>%{customdata:,.0f} kWh previstos<extra></extra>")
    style(fig, "Fecha · años naturales", "GWh/mes")
    return fig
