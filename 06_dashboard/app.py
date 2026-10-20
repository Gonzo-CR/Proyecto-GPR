"""UPV Green Campus Analytics – Sprint 1 minimum viable Streamlit dashboard.

Run from project root: streamlit run 06_dashboard/app.py
"""
from __future__ import annotations

import streamlit as st
import pandas as pd
from data import CAMPUSES, annual_totals, filter_monthly, monthly_for_year, read_monthly_data

st.set_page_config(
    page_title="Green Campus Analytics | UPV",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.block-container {max-width: 1160px; padding-top: 2rem;}
h1, h2, h3 {letter-spacing: -.025em;}
[data-testid="stMetric"] {
  background: #eaf5ef; border: 1px solid #d2e6db;
  border-radius: 12px; padding: 14px 18px;
}
[data-testid="stMetricLabel"] {color: #315947;}
</style>
""", unsafe_allow_html=True)

@st.cache_data(show_spinner=False)
def load_data():
    return read_monthly_data()

st.title("🌿 Green Campus Analytics")
st.caption("Universitat Politècnica de València · Energy consumption · Sprint 1 MVP")

try:
    campus_data, upv_data = load_data()
except (FileNotFoundError, ValueError, KeyError, pd.errors.ParserError) as error:
    st.error(f"Unable to load validated monthly energy datasets: {error}")
    st.info("Check the versioned CSV files in 03_datos_procesados/integracion/.")
    st.stop()

years = sorted(int(y) for y in upv_data["anio"].unique())
with st.sidebar:
    st.header("Explore energy")
    campus_name = st.selectbox("Campus", ["All campuses", *CAMPUSES], index=0,
                               format_func=lambda x: {"ALCOI": "Alcoi", "GANDIA": "Gandia",
                                                      "VERA": "Vera"}.get(x, x))
    selected_year = st.selectbox("Year (monthly detail)", years, index=len(years)-1)
    st.divider()
    st.markdown("**Included in Sprint 1**")
    st.caption("Annual and monthly energy use, campus selection and source notes.")
    st.markdown("**Planned for Sprint 2**")
    st.caption("Emissions, renewable energy, enrollments and sensitivity analysis.")

selected_monthly = filter_monthly(campus_data, upv_data, campus_name)
annual = annual_totals(selected_monthly)
year_months = monthly_for_year(selected_monthly, selected_year)
selected_total = float(year_months["energia_kwh"].sum())
previous = annual.loc[annual["anio"] == selected_year - 1, "energia_kwh"]
change = (selected_total / float(previous.iloc[0]) - 1) * 100 if len(previous) and previous.iloc[0] > 0 else None
available_months = year_months["mes"].nunique()

st.subheader("Energy overview")
m1, m2, m3 = st.columns(3)
m1.metric(f"Energy in {selected_year}", f"{selected_total/1e6:,.2f} GWh",
          delta=f"{change:+.1f}% vs. previous year" if change is not None else None)
m2.metric("Available months", f"{available_months} / 12")
m3.metric("Historical coverage", f"{years[0]}–{years[-1]}")
if available_months < 12:
    st.warning("The selected year has fewer than 12 monthly records. The annual total is incomplete.")

st.subheader("Annual energy consumption")
st.caption(f"Annual totals for {campus_name} · GWh. The selected campus is applied to both charts.")
st.line_chart(annual.set_index("anio")[["energy_gwh"]], x_label="Calendar year",
              y_label="Energy (GWh)", height=325)

st.subheader(f"Monthly energy consumption · {selected_year}")
st.bar_chart(year_months.set_index("mes")[["energy_gwh"]], x_label="Month (1–12)",
             y_label="Energy (GWh)", height=300)

st.subheader(f"Campus comparison · {selected_year}")
comparison = (campus_data.loc[campus_data["anio"] == selected_year]
              .groupby("campus", as_index=False)["energia_kwh"].sum())
comparison["Energy (GWh)"] = comparison["energia_kwh"] / 1e6
comparison["Campus"] = comparison["campus"].map(
    {"VERA": "Vera", "ALCOI": "Alcoi", "GANDIA": "Gandia"})
st.bar_chart(comparison.set_index("Campus")[["Energy (GWh)"]], y_label="Energy (GWh)",
             height=255)

with st.expander("Sources and interpretation", expanded=True):
    st.markdown("""
    **Source:** [UPV Transparency Portal](https://www.upv.es/contenidos/PORTRANSV4/).
    The dashboard uses the versioned monthly UPV and campus energy CSV datasets
    in `03_datos_procesados/integracion/` (2015–2025).

    - Energy is reported in **kWh** in the source and converted to **GWh** for display
      (1 GWh = 1,000,000 kWh).
    - Monthly campus values reconcile with published monthly UPV totals.
    - Years shown here are **calendar years**, not academic years.
    - This MVP displays **consumption only**. Carbon emissions, intensity per
      enrollment and other environmental indicators are reserved for Sprint 2.
    """)
