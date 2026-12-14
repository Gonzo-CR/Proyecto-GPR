"""Real Chrome acceptance checks; no remote deployment is performed.

Run against a local server; captures and a machine-readable report are saved.
"""
import argparse
import csv
import hashlib
from datetime import datetime
import json
import re
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
ROUTES = (
    ("Inicio", "/", "UPV Green Campus Analytics", 0),
    ("Energía UPV", "/energia", "Consumo energético de la UPV", 2),
    ("Campus", "/campus", "Consumo por campus", 1),
    ("Medio ambiente", "/ambiente", "Indicadores ambientales", 1),
    ("Matrículas", "/matriculas", "Matrículas e indicadores normalizados", 1),
    ("Fuentes", "/fuentes", "Fuentes y metodología", 0),
    ("Resultados y conclusiones", "/hoja-de-ruta", "Resultados y conclusiones", 0),
)
SIZES = [(1920, 1080), (1366, 768), (1280, 720), (768, 1024), (390, 844)]


def clean(page, plots=None):
    # Let the browser dispatch widget changes, then wait for the real server
    # completion signal before traversing chart elements replaced by a rerun.
    page.wait_for_timeout(150)
    expect(page.get_by_test_id("stApp")).to_have_attribute("data-test-script-state", "notRunning")
    expect(page.locator(".project-footer")).to_be_attached()
    expect(page.get_by_test_id("stException")).to_have_count(0)
    expect(page.get_by_test_id("stAlert").filter(has_text="Esta sección no se puede mostrar")).to_have_count(0)
    if plots is not None:
        expect(page.get_by_test_id("stPlotlyChart")).to_have_count(plots)
        for chart in page.get_by_test_id("stPlotlyChart").all():
            chart.scroll_into_view_if_needed()
            expect(chart.locator(".main-svg").first).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "Horizontal document overflow"
    assert page.get_by_test_id("stMain").evaluate("e => e.scrollWidth <= e.clientWidth + 1"), "Horizontal main overflow"
    menu = page.locator(".st-key-site-nav")
    expect(menu.get_by_role("link")).to_have_count(7)
    assert menu.get_by_role("link").evaluate_all("els => els.every(e => getComputedStyle(e).textDecorationLine === 'none')"), "Default link underline"


def choose(page, label, value):
    page.get_by_role("combobox", name=re.compile(re.escape(label) + r"$")).click()
    page.get_by_role("option", name=value, exact=True).click()


def analysis(page, name, plots):
    page.get_by_test_id("stRadio").get_by_text(name, exact=True).click()
    expect(page.get_by_role("radio", name=name, exact=True)).to_be_checked()
    titles = {"Estacionalidad": "Consumo mensual dentro de cada curso",
              "Previsión 2026": "Histórico observado y previsión de referencia",
              "Serie mensual": "Consumo mensual entre 2015 y 2025",
              "Consumo registrado": "Consumo mensual en 2025",
              "Matrículas": "Matrículas por curso académico",
              "Base 100": "Energía, matrículas e intensidad · base 100",
              "Variaciones": "Cambios frente al curso anterior",
              "Relación estadística": "Relación entre matrículas y energía"}
    expect(page.get_by_role("heading", name=titles[name], exact=True)).to_be_visible()
    clean(page, plots)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8510")
    parser.add_argument("--channel", default="chrome")
    parser.add_argument("--output", type=Path, default=ROOT / "08_entregas/entrega_final")
    args = parser.parse_args()
    origin = args.url.rstrip("/")
    if urlsplit(origin).hostname not in {"localhost", "127.0.0.1"}:
        parser.error("--url must target a local server")
    for attempt in range(30):
        try:
            with urllib.request.urlopen(origin + "/_stcore/health", timeout=2) as response:
                if response.status == 200:
                    break
        except OSError:
            if attempt == 29:
                raise
            time.sleep(1)
    captures = args.output / "CAPTURAS"
    captures.mkdir(parents=True, exist_ok=True)
    report = {"date_madrid": datetime.now(ZoneInfo("Europe/Madrid")).isoformat(),
              "browser": "Chrome", "url": origin, "routes": [], "interaction_groups": [], "errors": []}
    console_errors = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=args.channel)
        report["browser_version"] = browser.version
        page = browser.new_page()
        page.on("pageerror", lambda e: console_errors.append(str(e)))
        for width, height in SIZES:
            page.set_viewport_size({"width": width, "height": height})
            size = f"{width}x{height}"
            page.goto(origin)
            expect(page.locator(".hero-image")).to_have_js_property("complete", True)
            assert page.locator(".hero-image").evaluate("img => img.naturalWidth") == 1280
            for label, route, title, count in ROUTES:
                # Native navigation, then direct route and reload: each exercises a different entry path.
                page.locator(".st-key-site-nav").get_by_role("link", name=label, exact=True).click()
                expect(page).to_have_url(origin + route)
                expect(page.get_by_role("heading", name=title, exact=True)).to_be_visible()
                clean(page, count)
                page.goto(origin + route)
                expect(page.get_by_role("heading", name=title, exact=True)).to_be_visible()
                page.reload()
                expect(page.get_by_role("heading", name=title, exact=True)).to_be_visible()
                clean(page, count)
                page.locator(".st-key-masthead").scroll_into_view_if_needed()
                filename = f"{route.strip('/') or 'inicio'}_{size}.jpg"
                page.screenshot(path=str(captures / filename), full_page=False, type="jpeg", quality=78)
                report["routes"].append({"route": route, "viewport": size, "navigation": "passed", "direct": "passed", "reload": "passed", "capture": "CAPTURAS/" + filename})
                for i, chart in enumerate(page.get_by_test_id("stPlotlyChart").all()):
                    chart.screenshot(path=str(captures / f"{route.strip('/') or 'inicio'}_grafico{i + 1}_{size}.jpg"), type="jpeg", quality=78)
                if route == "/":
                    page.locator(".st-key-result-cards").screenshot(path=str(captures / f"inicio_resultados_{size}.jpg"), type="jpeg", quality=78)
                print(f"PASS {size} {route}", flush=True)

            def extra(name):
                page.locator(".st-key-masthead").scroll_into_view_if_needed()
                page.screenshot(path=str(captures / f"{name}_{size}.jpg"), full_page=False, type="jpeg", quality=78)
                for i, chart in enumerate(page.get_by_test_id("stPlotlyChart").all()):
                    chart.screenshot(path=str(captures / f"{name}_grafico{i + 1}_{size}.jpg"), type="jpeg", quality=78)

            page.goto(origin + "/energia")
            expect(page.get_by_role("heading", name="Consumo energético de la UPV", exact=True)).to_be_visible()
            analysis(page, "Estacionalidad", 1)
            extra("energia_estacionalidad")
            analysis(page, "Previsión 2026", 1)
            expect(page.get_by_role("heading", name="Previsión mensual de 2026", exact=True)).to_be_visible()
            extra("energia_prevision")
            analysis(page, "Serie mensual", 2)
            choose(page, "Año", "2022")
            expect(page.get_by_role("heading", name="Los doce meses de 2022", exact=True)).to_be_visible()
            clean(page, 2)
            # Actual Plotly hover in the yearly bars.
            point = page.get_by_test_id("stPlotlyChart").nth(1).locator(".barlayer .point path").first
            point.scroll_into_view_if_needed()
            box = point.bounding_box()
            # Plotly receives hover through its transparent drag layer.
            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
            expect(page.locator(".hoverlayer").filter(has_text="kWh")).to_be_visible()
            extra("energia_mensual")
            report["interaction_groups"].append({"viewport": size, "group": "energy_all_modes_year_and_hover", "result": "passed"})

            page.goto(origin + "/campus")
            expect(page.get_by_role("heading", name="Consumo por campus", exact=True)).to_be_visible()
            choose(page, "Indicador por superficie", "Electricidad de red por superficie")
            clean(page, 1)
            # Clear selection through actual multiselect controls; empty state and recovery.
            campus = page.get_by_test_id("stMultiSelect")
            campus.get_by_role("button", name="Clear all").click()
            expect(page.get_by_text("Elige al menos un campus para consultar el indicador por superficie.", exact=True)).to_be_visible()
            campus.get_by_role("combobox").click()
            page.get_by_role("option", name="Gandia", exact=True).click()
            page.keyboard.press("Escape")
            clean(page, 1)
            extra("campus_red_gandia")
            analysis(page, "Consumo registrado", 5)
            choose(page, "Año de la serie mensual", "2022")
            expect(page.get_by_role("heading", name="Consumo mensual en 2022", exact=True)).to_be_visible()
            clean(page, 5)
            extra("campus_historico")
            report["interaction_groups"].append({"viewport": size, "group": "campus_surface_empty_and_monthly", "result": "passed"})

            page.goto(origin + "/ambiente")
            expect(page.get_by_role("heading", name="Indicadores ambientales", exact=True)).to_be_visible()
            choose(page, "Periodo", "Histórico completo (2015–2025)")
            clean(page, 1)
            for indicator in ["Energía total por superficie", "Electricidad de red por superficie", "Emisiones indirectas por trabajador", "Emisiones directas por trabajador"]:
                choose(page, "Indicador", indicator)
                clean(page, 0 if indicator == "Emisiones indirectas por trabajador" else 1)
            report["interaction_groups"].append({"viewport": size, "group": "environment_all_indicators", "result": "passed"})

            page.goto(origin + "/matriculas")
            expect(page.get_by_role("heading", name="Matrículas e indicadores normalizados", exact=True)).to_be_visible()
            for name in ["Matrículas", "Base 100", "Variaciones", "Relación estadística"]:
                analysis(page, name, 1)
                extra("matriculas_" + {"Matrículas": "registros", "Base 100": "base100", "Variaciones": "variaciones", "Relación estadística": "correlacion"}[name])
            analysis(page, "Variaciones", 1)
            page.get_by_test_id("stRadio").get_by_text("Acumulada", exact=True).click()
            expect(page.get_by_role("heading", name="Cambios desde el curso base 2015-16", exact=True)).to_be_visible()
            clean(page, 1)
            choose(page, "Indicador de la tabla de evolución", "Matrículas")
            expect(page.locator(".evolution-table")).to_contain_text("30.876")
            expect(page.locator(".evolution-table")).to_contain_text("+33,00 %")
            extra("matriculas_acumuladas")
            # The percentages are real SVG hover labels, not text overlays.
            point = page.get_by_test_id("stPlotlyChart").locator(".barlayer .point path").nth(9)
            point.scroll_into_view_if_needed()
            box = point.bounding_box()
            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
            expect(page.locator(".hoverlayer").filter(has_text="Referencia:")).to_be_visible()
            table = page.locator(".evolution-table")
            if width <= 640:
                # A long table scrolls inside Streamlit's main area. An element
                # screenshot would include clipped blank space beyond the viewport.
                table.locator("caption").scroll_into_view_if_needed()
                page.screenshot(path=str(captures / f"tabla_evolucion_{size}.jpg"), type="jpeg", quality=78)
                table.locator("tbody tr").last.scroll_into_view_if_needed()
                page.screenshot(path=str(captures / f"tabla_evolucion_final_{size}.jpg"), type="jpeg", quality=78)
            else:
                table.screenshot(path=str(captures / f"tabla_evolucion_{size}.jpg"), type="jpeg", quality=78)
            analysis(page, "Relación estadística", 1)
            choose(page, "Comparación estadística", "Cambios entre cursos")
            clean(page, 1)
            extra("matriculas_cambios_estadisticos")
            report["interaction_groups"].append({"viewport": size, "group": "enrollment_all_modes_statistics", "result": "passed"})

            page.goto(origin + "/fuentes")
            expect(page.get_by_role("heading", name="Fuentes y metodología", exact=True)).to_be_visible()
            for summary in page.locator("details summary").all():
                summary.click()
                clean(page)
            with page.expect_download() as downloaded:
                page.get_by_role("button", name="dataset_upv_por_curso_academico.csv", exact=True).click()
            download = downloaded.value
            assert download.suggested_filename == "dataset_upv_por_curso_academico.csv"
            saved = Path(download.path())
            assert "curso_academico" in saved.read_text(encoding="utf-8-sig")
            report["interaction_groups"].append({"viewport": size, "group": "source_csv_download", "result": "passed"})
            # Home shortcuts, history and old query links.
            page.goto(origin)
            page.locator(".st-key-hero-action").get_by_role("link").click()
            expect(page).to_have_url(origin + "/energia")
            page.go_back()
            expect(page.get_by_role("heading", name="UPV Green Campus Analytics", exact=True)).to_be_visible()
            page.locator(".st-key-jump-grid").get_by_role("link", name=re.compile("Medio ambiente$")).click()
            expect(page).to_have_url(origin + "/ambiente")
            page.goto(origin + "/?vista=matriculas")
            expect(page).to_have_url(origin + "/matriculas")
            clean(page, 1)
            report["interaction_groups"].append({"viewport": size, "group": "source_expanders_home_history_legacy", "result": "passed"})
        browser.close()
    capture_files = sorted(captures.glob("*.jpg"))
    with (captures / "manifest.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["archivo", "bytes", "sha256"])
        for path in capture_files:
            writer.writerow([path.name, path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest()])
    report["capture_count"] = len(capture_files)
    report["capture_bytes"] = sum(path.stat().st_size for path in capture_files)
    report["errors"] = console_errors
    assert not console_errors, console_errors
    report["passed_route_cases"] = len(report["routes"])
    report["passed_interaction_groups"] = len(report["interaction_groups"])
    report["failed"] = 0
    report["skipped"] = 0
    (args.output / "browser_results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {len(report['routes'])} route/resolution cases and {len(report['interaction_groups'])} interaction groups", flush=True)


if __name__ == "__main__":
    main()
