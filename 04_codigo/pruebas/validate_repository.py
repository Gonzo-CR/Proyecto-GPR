"""Comprobar integridad de originales y salida mensual antes de una entrega."""

from pathlib import Path
import ast
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]


def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    manifest = csv_rows(ROOT / "07_documentacion/inventario_datasets/inventario_importacion_github.csv")
    originals = [row for row in manifest if row["estado"] == "incluido" and
                 row["destino_repositorio"].startswith("01_datos_originales/")]
    if not originals:
        raise ValueError("Falta la referencia de integridad de originales")
    for row in originals:
        path = ROOT / row["destino_repositorio"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256_original"]:
            raise ValueError("Original modificado: " + row["destino_repositorio"])
    audit = csv_rows(ROOT / "05_resultados/informes_auditoria/auditoria_calidad_datasets.csv")
    expected = {row["destino_repositorio"] for row in originals}
    if {row["archivo"] for row in audit} != expected:
        raise ValueError("La auditoria no cubre todos los originales")
    if any(row["estado_validacion"] != "descargado_y_leible" for row in audit):
        raise ValueError("La auditoria tiene incidencias que requieren revision")
    monthly = csv_rows(ROOT / "02_datos_intermedios/limpieza/energia_mensual_upv_normalizada.csv")
    keys = [(int(row["anio"]), int(row["mes"])) for row in monthly]
    if not keys or len(keys) != len(set(keys)):
        raise ValueError("Salida mensual vacia o con periodos duplicados")
    if any(not 1 <= month <= 12 for _, month in keys):
        raise ValueError("Mes fuera del intervalo 1-12")
    if any(float(row["energia_kwh"]) < 0 for row in monthly):
        raise ValueError("Consumo mensual negativo")
    for path in (ROOT / "04_codigo").rglob("*.py"):
        ast.parse(path.read_text(encoding="utf-8-sig"), filename=path.name)
    for path in (ROOT / "07_documentacion/fuentes/metadata").glob("*.json"):
        metadata = json.loads(path.read_text(encoding="utf-8"))
        if metadata.get("license_id") != "odc-by":
            raise ValueError("Revisar licencia de " + path.name)
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if relative.parts[0] in {".git", ".venv", "venv", "env"} or not path.is_file():
            continue
        if path.stat().st_size >= 100_000_000:
            raise ValueError("Archivo >=100 MB: " + path.relative_to(ROOT).as_posix())
        if path.suffix in {".md", ".csv", ".json", ".txt", ".py"}:
            text = path.read_bytes().decode("utf-8-sig", errors="replace")
            if re.search(r"[A-Za-z]:[\\/](?:Users|home)[\\/]", text):
                raise ValueError("Ruta personal: " + path.relative_to(ROOT).as_posix())
            if re.search(r"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----", text):
                raise ValueError("Posible credencial: " + path.relative_to(ROOT).as_posix())
    print(f"OK: {len(originals)} originales intactos, {len(audit)} auditorias, {len(monthly)} filas mensuales")


if __name__ == "__main__":
    main()
