from pathlib import Path
import hashlib, re, pandas as pd
ROOT=Path(__file__).resolve().parents[2]

def extract_periods(df):
    column = next((name for name in ['PERIODO', 'CURSO'] if name in df.columns), None)
    if column is None:
        return ''
    periods = set()
    for value in df[column].dropna().astype(str):
        value = value.strip()
        if re.fullmatch(r'20\d{2}(?:[,.]0+)?', value):
            periods.add(value[:4])
        elif re.fullmatch(r'20\d{2}[-/](?:\d{2}|20\d{2})', value):
            periods.add(value)
    return ', '.join(sorted(periods))
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()
def read(p):
    for enc in ['utf-8-sig','utf-8','latin1','cp1252']:
        try: txt=p.read_text(encoding=enc,errors='strict')
        except Exception: continue
        header=txt.splitlines()[0] if txt.splitlines() else ''
        sep=';' if ';' in header else ('\t' if '\t' in header else ',')
        try: return pd.read_csv(p,sep=sep,encoding=enc,dtype=str),enc,sep,txt
        except Exception: pass
    return None,'','',''
rows=[]
for p in sorted((ROOT/'01_datos_originales').rglob('*.csv')):
    df,enc,sep,text=read(p)
    camps=', '.join(sorted({c for c in ['Vera','Gandia','Gandía','Alcoy','Alcoi'] if c.lower() in text.lower()}))
    if df is None:
        rows.append({'archivo':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'estado_validacion':'error_lectura','incidencias':'No se pudo leer','encoding':enc,'separador':sep})
        continue
    nulos=int(df.isna().sum().sum()); dups=int(df.duplicated().sum())
    inc=[]
    if len(df)==0: inc.append('CSV sin filas')
    if nulos: inc.append(f'{nulos} valores nulos')
    if dups: inc.append(f'{dups} filas duplicadas exactas')
    rows.append({'archivo':p.relative_to(ROOT).as_posix(),'nombre_archivo':p.name,'sha256':sha(p),'encoding':enc,'separador':sep,'decimal_detectado':'coma' if re.search(r'\d+,\d{2,6}',text) else 'punto/no_detectado','filas':len(df),'columnas':len(df.columns),'columnas_nombre':' | '.join(map(str,df.columns)),'anios':extract_periods(df),'campus_detectados':camps,'nulos':nulos,'duplicados':dups,'estado_validacion':'descargado_y_leible' if not inc else 'descargado_con_incidencias','incidencias':'; '.join(inc) if inc else 'Sin incidencias automaticas criticas'})
out=ROOT/'05_resultados/informes_auditoria/auditoria_calidad_datasets.csv'
out.parent.mkdir(parents=True,exist_ok=True)
df=pd.DataFrame(rows)
df.to_csv(out,index=False,encoding='utf-8-sig')
print(df['estado_validacion'].value_counts().to_string())
