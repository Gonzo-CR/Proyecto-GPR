"""Check the attached Excel against the versioned enrollment projection (read-only)."""
import argparse
import csv
from pathlib import Path
import sys

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "06_dashboard"))
from data import read_enrollment


def inspect_excel(path):
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        if len(book.worksheets) != 2:
            raise ValueError("Se esperaban dos hojas.")
        structured, serialized = book.worksheets
        rows = list(structured.values)
        if not str(rows[0][0]).startswith("Column"):
            raise ValueError("No se encontró el encabezado genérico esperado.")
        tables = (rows[1:], list(csv.reader(str(row[0]) for row in serialized.values)))
        observed = []
        for sheet, table in zip(book.worksheets, tables):
            columns, *records = table
            indexes = [columns.index(name) for name in ("curso_inicio", "matriculas_inicio")]
            markers = [(line, columns[col]) for line, row in enumerate(records, start=2)
                       for col, value in enumerate(row) if str(value).strip() in {"42", "42.0", "42,0"}]
            print(f"{sheet.title}: {len(records)} registros; campos con 42 aislado: {markers}")
            pairs = []
            for row in records:
                course, count = (row[col] for col in indexes)
                if course in ("", None) and count in ("", None):
                    continue
                pairs.append((str(course), int(count)))
            observed.append(pairs)
        tracked = list(read_enrollment().itertuples(index=False, name=None))
        if any(pairs != tracked for pairs in observed):
            raise ValueError("La proyección curso_inicio/matriculas_inicio no coincide con Git.")
        print(f"OK: {len(tracked)} cursos de ambas hojas coinciden con el CSV versionado.")
    finally:
        book.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("excel", type=Path)
    inspect_excel(parser.parse_args().excel)
