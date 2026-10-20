"""Data access and validation for the Sprint 1 Streamlit MVP.

Only the two versioned monthly energy datasets are used. Environmental and
enrollment indicators are deliberately reserved for Sprint 2.
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "03_datos_procesados" / "integracion"
CAMPUS_FILE = DATA_DIR / "energia_mensual_campus_normalizada.csv"
UPV_FILE = DATA_DIR / "energia_mensual_upv_normalizada.csv"
CAMPUSES = ("ALCOI", "GANDIA", "VERA")


def read_monthly_data(data_dir: Path = DATA_DIR):
    """Load CSVs with explicit keys and fail clearly if their contents disagree."""
    campus_path = data_dir / CAMPUS_FILE.name
    upv_path = data_dir / UPV_FILE.name
    campus = pd.read_csv(campus_path, encoding="utf-8-sig",
                         usecols=["anio", "mes", "campus", "energia_kwh"])
    upv = pd.read_csv(upv_path, encoding="utf-8-sig",
                      usecols=["anio", "mes", "energia_kwh"])
    for df, columns, label in (
        (campus, ["anio", "mes", "campus"], "Campus"),
        (upv, ["anio", "mes"], "UPV"),
    ):
        if df.empty or df.duplicated(columns).any():
            raise ValueError(f"{label}: empty data or duplicate year/month keys")
        if df[["anio", "mes", "energia_kwh"]].isna().any().any():
            raise ValueError(f"{label}: missing year, month, or energy")
        if not df["mes"].between(1, 12).all():
            raise ValueError(f"{label}: month outside 1–12")
        if (df["energia_kwh"] < 0).any():
            raise ValueError(f"{label}: negative energy consumption")
    if set(campus["campus"]) != set(CAMPUSES):
        raise ValueError("Unexpected campus names")
    grouped = campus.groupby(["anio", "mes"], as_index=False)["energia_kwh"].sum()
    compared = upv.merge(grouped, on=["anio", "mes"], how="outer",
                         validate="one_to_one", suffixes=("_upv", "_campus"),
                         indicator=True)
    if (compared["_merge"] != "both").any() or not (
        (compared["energia_kwh_upv"] - compared["energia_kwh_campus"]).abs() <= 1e-5
    ).all():
        raise ValueError("Monthly UPV values do not reconcile with campus totals")
    return campus, upv


def filter_monthly(campus: pd.DataFrame, upv: pd.DataFrame, campus_name: str):
    """Select one campus or official UPV totals, preserving monthly granularity."""
    if campus_name == "All campuses":
        return upv[["anio", "mes", "energia_kwh"]].copy()
    if campus_name not in CAMPUSES:
        raise ValueError(f"Unknown campus: {campus_name}")
    return campus.loc[campus["campus"] == campus_name,
                      ["anio", "mes", "energia_kwh"]].copy()


def annual_totals(monthly: pd.DataFrame):
    """Yearly energy in GWh, computed from the displayed monthly series."""
    return (monthly.groupby("anio", as_index=False)["energia_kwh"].sum()
            .assign(energy_gwh=lambda df: df["energia_kwh"] / 1e6)
            .sort_values("anio"))


def monthly_for_year(monthly: pd.DataFrame, year: int):
    """Return all twelve months of the chosen year as GWh."""
    result = monthly.loc[monthly["anio"] == year,
                         ["mes", "energia_kwh"]].sort_values("mes").copy()
    result["energy_gwh"] = result["energia_kwh"] / 1e6
    return result
