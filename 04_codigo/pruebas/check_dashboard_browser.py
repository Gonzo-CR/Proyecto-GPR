"""Run against a local Streamlit server to catch blocked clicks and broken routes."""
import argparse
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

ROUTES = (
    ("Energía UPV", "/energia", "Consumo energético de la UPV"),
    ("Campus", "/campus", "Consumo por campus"),
    ("Medio ambiente", "/ambiente", "Indicadores ambientales"),
    ("Matrículas", "/matriculas", "Matrículas registradas"),
    ("Fuentes", "/fuentes", "Fuentes y metodología"),
    ("Próximos pasos", "/hoja-de-ruta", "Próximos pasos"),
    ("Inicio", "/", "UPV Green Campus Analytics"),
)


def check_menu(page, origin):
    menu = page.locator(".st-key-site-nav")
    for label, path, heading in ROUTES:
        menu.get_by_role("link", name=label, exact=True).click()
        expect(page).to_have_url(origin + path)
        expect(page.get_by_role("heading", name=heading, exact=True)).to_be_visible()
        expect(page.get_by_test_id("stException")).to_have_count(0)
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8502")
    parser.add_argument("--channel", help="Use an installed Chrome or Edge (chrome or msedge).")
    args = parser.parse_args()
    origin = args.url.rstrip("/")
    if urlsplit(origin).hostname not in {"localhost", "127.0.0.1"}:
        parser.error("--url must point to a local Streamlit server.")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel)
        page = browser.new_page(viewport={"width": 1366, "height": 768})
        page.goto(origin + "/")
        expect(page.locator(".hero-image")).to_have_js_property("complete", True)
        assert page.locator(".hero-image").evaluate("img => img.naturalWidth") > 0
        check_menu(page, origin)
        page.get_by_role("link", name="Explorar la energía").click()
        expect(page).to_have_url(origin + "/energia")
        expect(page.get_by_text("2015–2025 · 132 observaciones disponibles · kWh")).to_be_visible()
        page.get_by_role("combobox", name="Año").click()
        page.get_by_role("option", name="2022", exact=True).click()
        expect(page.get_by_text("2022 · 12 observaciones disponibles · kWh")).to_be_visible()
        page.locator(".st-key-site-nav").get_by_role("link", name="Campus", exact=True).click()
        expect(page).to_have_url(origin + "/campus")
        page.go_back()
        expect(page.get_by_role("heading", name="Consumo energético de la UPV", exact=True)).to_be_visible()
        page.reload()
        expect(page.get_by_role("heading", name="Consumo energético de la UPV", exact=True)).to_be_visible()
        page.goto(origin + "/?vista=matriculas")
        expect(page).to_have_url(origin + "/matriculas")
        expect(page.get_by_role("heading", name="Matrículas registradas", exact=True)).to_be_visible()

        page.set_viewport_size({"width": 390, "height": 844})
        check_menu(page, origin)
        page.locator(".st-key-jump-grid").get_by_role("link", name="Medio ambiente").click()
        expect(page).to_have_url(origin + "/ambiente")
        expect(page.get_by_role("heading", name="Indicadores ambientales", exact=True)).to_be_visible()
        browser.close()
    print("OK: escritorio y movil, siete enlaces, portada, filtro, Atras, recarga y marcador.")


if __name__ == "__main__":
    main()
