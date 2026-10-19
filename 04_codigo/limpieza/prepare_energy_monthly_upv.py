from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]; SRC=ROOT/'01_datos_originales/energia/consumo_mensual_upv'; OUT=ROOT/'02_datos_intermedios/limpieza/energia_mensual_upv_normalizada.csv'
frames=[]
for p in sorted(SRC.glob('*.csv')):
    df=pd.read_csv(p,sep=';',encoding='utf-8-sig',dtype=str); cols={c.upper().strip():c for c in df.columns}
    if {'PERIODO','MES','VALOR'}<=set(cols): frames.append(pd.DataFrame({'anio':df[cols['PERIODO']].str.replace(',000000','',regex=False).astype(int),'mes':df[cols['MES']].str.replace(',000000','',regex=False).astype(int),'energia_kwh':df[cols['VALOR']].str.replace('.','',regex=False).str.replace(',','.',regex=False).astype(float),'archivo_origen':p.name}))
out=pd.concat(frames,ignore_index=True).drop_duplicates().sort_values(['anio','mes']); OUT.parent.mkdir(parents=True,exist_ok=True); out.to_csv(OUT,index=False,encoding='utf-8-sig'); print(OUT)
