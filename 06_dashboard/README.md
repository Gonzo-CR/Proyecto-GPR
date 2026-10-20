# Sprint 1 MVP — Green Campus Analytics (Streamlit)

## Scope
A deliberately minimal single-page energy dashboard with:
- UPV or Alcoi/Gandia/Vera campus selector.
- Year selector (2015–2025) for monthly detail and campus comparison.
- Yearly consumption time series in GWh.
- Monthly consumption bar chart for the selected calendar year in GWh.
- Campus comparison for the selected year.
- Source, units, and limitations.

No CO₂ metrics, renewable energy, enrollments, sensitivity analysis, additional pages, or deployment are included in Sprint 1.

## Data
Only the **versioned** monthly CSV files are required:
- `03_datos_procesados/integracion/energia_mensual_campus_normalizada.csv`
- `03_datos_procesados/integracion/energia_mensual_upv_normalizada.csv`

`06_dashboard/data.py` checks unique keys, expected campuses, months, nonnegative measurements, and reconciles each UPV monthly total with the three campus measurements. Validation failure stops the app with an error rather than displaying misleading figures.

## How to run locally
From the **root of the repository**, on Python 3.11 or later:

```bash
git fetch origin
git switch --track origin/SCRUM-28-streamlit-mvp
python -m pip install -r requirements.txt
python -m streamlit run 06_dashboard/app.py
```

For an already-existing local branch, use `git switch SCRUM-28-streamlit-mvp` and `git pull` instead.

Streamlit prints a local URL, usually `http://localhost:8501`, which can be opened in the browser. Stop it with Ctrl+C.

## Tests
```bash
python 04_codigo/pruebas/test_streamlit_mvp.py
python -m unittest discover -s 04_codigo/pruebas -p "test_*.py"
```

The first command checks 132 UPV-month observations, 396 campus-month observations, annual reconciliation, and the campus selection. The second runs all repository tests.

## Acceptance checklist
- App starts with versioned data without running raw-data preparation scripts.
- Campus and year choices update applicable charts and numeric indicators.
- Annual consumption and monthly consumption use GWh consistently.
- Monthly UPV total agrees with the sum of Alcoi/Gandia/Vera.
- Provenance and interpretation limits are visible.
- A different team member can reproduce the result locally.

## Jira and integration
Use a dedicated Jira ticket/feature for the Sprint 1 MVP. Open a PR against `main` after the team has tested the app. Reserve additional analytics and visual redesign for Sprint 2.

**Note:** The app is committed but must still be started and manually validated on a computer with Streamlit installed before treating this MVP as accepted.
