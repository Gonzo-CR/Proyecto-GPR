from pathlib import Path
import json, re, urllib.parse, urllib.request
import hashlib
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[2]
PACKAGES=[
('med-amb-consumo-energ-mes-upv','01_datos_originales/energia/consumo_mensual_upv','energia_mensual_upv','natural'),
('med-amb-consumo-energ-mensual','01_datos_originales/energia/consumo_mensual_campus','energia_mensual_campus','natural'),
('med-amb-consumo-energ-any-upv','01_datos_originales/energia/consumo_anual_upv','energia_anual_upv','natural'),
('med-amb-consumo-energ-anual','01_datos_originales/energia/consumo_anual_campus','energia_anual_campus','natural'),
('med-amb-consumo-total-energ','01_datos_originales/energia/consumo_total_por_superficie','energia_total_por_superficie','natural'),
('med-amb-consumo-energ-elec','01_datos_originales/energia/energia_red_por_superficie','energia_red_por_superficie','natural'),
('med-amb-consumo-energ-renov','01_datos_originales/energia/energia_renovable_por_trabajador','energia_renovable_por_trabajador','natural'),
('med-amb-superficie-construida','01_datos_originales/universidad/superficie_por_trabajador','superficie_construida_por_trabajador','natural'),
('med-amb-emis-indirect-efec-inv','01_datos_originales/emisiones/emisiones_indirectas','emisiones_indirectas','natural'),
('med-amb-emis-direct-efec-inv','01_datos_originales/emisiones/emisiones_directas_complementarias','emisiones_directas','natural'),
('numero-alumnos-matriculados','01_datos_originales/universidad/alumnos_matriculados','alumnos_matriculados','academic')]
def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'UPV-GPR/1.0'})
    with urllib.request.urlopen(req,timeout=30) as r: return r.read()
def ok(period,y):
    y=str(y or '')
    if period=='academic': return '/' in y and 2015<=int(y[:4])<=2024
    return y[:4].isdigit() and 2015<=int(y[:4])<=2025
def lab(period,y): return str(y).replace('/','_') if period=='academic' else str(y)[:4]
def existing_labels(outdir):
    labels=set()
    for p in outdir.glob('*.csv'):
        labels.update(re.findall(r'20\d{2}(?:_20\d{2})?',p.stem))
    return labels
def main():
    for slug,rel,base,period in PACKAGES:
        outdir=ROOT/rel; outdir.mkdir(parents=True,exist_ok=True); have=existing_labels(outdir)
        meta=json.loads(fetch('https://upvtransparent.upv.es/api/3/action/package_show?id='+urllib.parse.quote(slug)).decode('utf-8'))['result']
        for r in meta.get('resources',[]):
            if (r.get('format') or '').upper()!='CSV' or not ok(period,r.get('year')): continue
            label=lab(period,r.get('year'))
            if label in have: print('skip existing',slug,label); continue
            dest=outdir/f'{base}_{label}.csv'; data=fetch(r['url'])
            if data.lstrip().startswith(b'<'): print('invalid html',slug,label); continue
            with dest.open('xb') as handle:
                handle.write(data)
            have.add(label)
            record = {
                'dataset_id': slug,
                'periodo': label,
                'nombre_original': r.get('name'),
                'url_recurso': r['url'],
                'url_dataset': 'https://upvtransparent.upv.es/es/dataset/' + slug,
                'fecha_descarga_utc': datetime.now(timezone.utc).isoformat(),
                'ruta_archivo': dest.relative_to(ROOT).as_posix(),
                'sha256': hashlib.sha256(data).hexdigest(),
                'licencia': meta.get('license_id'),
                'url_licencia': meta.get('license_url'),
            }
            log = ROOT / '07_documentacion/fuentes/registro_descargas_adicionales.jsonl'
            log.parent.mkdir(parents=True, exist_ok=True)
            with log.open('a', encoding='utf-8') as handle:
                handle.write(json.dumps(record, ensure_ascii=False) + '\n')
            print('downloaded', dest.relative_to(ROOT).as_posix())
if __name__=='__main__': main()
