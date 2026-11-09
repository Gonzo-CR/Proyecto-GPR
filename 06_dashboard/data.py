"""Read the versioned, prepared snapshots without deriving measurements."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "03_datos_procesados" / "integracion"
UPV_FILE = "energia_mensual_upv_normalizada.csv"
CAMPUS_FILE = "energia_mensual_campus_normalizada.csv"
ANNUAL_FILE = "dataset_anual_campus.csv"
MASTER_FILE = "dataset_maestro_upv_anual.csv"
CAMPUSES = ("VERA", "GANDIA", "ALCOI")
CAMPUS_LABEL = {"VERA": "Vera", "GANDIA": "Gandia", "ALCOI": "Alcoi"}
YEARS = tuple(range(2015, 2026))
MONTHS = ("enero", "febrero", "marzo", "abril", "mayo", "junio",
          "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")
ANNUAL_FIELDS = (
    "energia_anual_kwh", "energia_total_kwh_m2", "energia_red_kwh_m2",
    "renovable_kwh_trabajador", "emisiones_indirectas_tco2e_trabajador",
    "emisiones_directas_tco2e_trabajador", "superficie_m2_trabajador",
)


def read_series(directory, name, keys, measurements, expected, *, complete=(), provenance=()):
    data = pd.read_csv(directory / name, encoding="utf-8-sig",
                       usecols=[*keys, *measurements, *provenance], float_precision="round_trip")
    actual = list(data[list(keys)].itertuples(index=False, name=None))
    if len(actual) != len(expected) or set(actual) != expected:
        raise ValueError(f"{name}: cobertura inesperada o claves repetidas.")
    for key in ("anio", "mes"):
        if key in keys:
            data[key] = data[key].astype("int64")
    for column in measurements:
        data[column] = pd.to_numeric(data[column], errors="raise")
        observed = data[column].dropna()
        if observed.lt(0).any() or observed.eq(float("inf")).any():
            raise ValueError(f"{name}: valores inválidos en {column}.")
        if column in complete and data[column].isna().any():
            raise ValueError(f"{name}: faltan observaciones de {column}.")
    return data.sort_values(list(keys)).reset_index(drop=True)


def read_monthly_data(data_dir=DATA_DIR):
    monthly_keys = {(year, month) for year in YEARS for month in range(1, 13)}
    upv = read_series(data_dir, UPV_FILE, ("anio", "mes"), ("energia_kwh",),
                      monthly_keys, complete=("energia_kwh",), provenance=("archivo_origen",))
    campus = read_series(
        data_dir, CAMPUS_FILE, ("anio", "mes", "campus"), ("energia_kwh",),
        {(year, month, campus) for year, month in monthly_keys for campus in CAMPUSES},
        complete=("energia_kwh",), provenance=("campus_original", "archivo_origen", "fila_origen"),
    )
    return campus, upv


def read_annual_campus(data_dir=DATA_DIR):
    return read_series(
        data_dir, ANNUAL_FILE, ("anio", "campus"), ANNUAL_FIELDS,
        {(year, campus) for year in YEARS for campus in CAMPUSES},
        complete=("energia_anual_kwh",),
    )


def read_enrollment(data_dir=DATA_DIR):
    # Allowlist: none of the energy, ratio or comparison columns is loaded here.
    data = pd.read_csv(data_dir / MASTER_FILE, usecols=["curso_inicio", "matriculas_inicio"])
    present = data["curso_inicio"].notna()
    if not present.equals(data["matriculas_inicio"].notna()):
        raise ValueError("Matrículas: curso y valor deben aparecer juntos.")
    data = data.loc[present].sort_values("curso_inicio").reset_index(drop=True)
    expected = [f"{year}-{str(year + 1)[-2:]}" for year in YEARS[:-1]]
    numbers = pd.to_numeric(data["matriculas_inicio"], errors="raise")
    if (data["curso_inicio"].tolist() != expected or
            not numbers.gt(0).all() or numbers.eq(42).any() or
            not numbers.map(lambda value: float(value).is_integer()).all()):
        raise ValueError("Matrículas: cobertura o recuentos no validados.")
    return data.assign(matriculas_inicio=numbers.astype("int64"))


def select(data, *, year=None, campuses=None):
    if year is not None:
        data = data.loc[data["anio"].eq(year)]
    if campuses is not None:
        data = data.loc[data["campus"].isin(campuses)]
    return data


def monthly_dates(data):
    return pd.to_datetime({"year": data["anio"], "month": data["mes"], "day": 1})
