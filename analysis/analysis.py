"""Unit economics: MRR, churn, LTV/CAC y payback por canal (datos sintéticos). Verificación pandas == SQL."""
import pandas as pd, numpy as np, json, sqlite3
d=pd.read_csv("data/suscripciones.csv"); M=24; GM=.80  # margen bruto supuesto
mrr=np.array([d[(d.idx_alta<=t)&(d.idx_baja>t)].plan_usd.sum() for t in range(M)])
act=np.array([((d.idx_alta<=t)&(d.idx_baja>t)).sum() for t in range(M)])
meses=pd.period_range("2024-01",periods=M,freq="M").astype(str)
ts=pd.DataFrame(dict(mes=meses,mrr=mrr,clientes=act))
# churn mensual de clientes por canal = bajas / cliente-meses
rows=[]
for ch,g in d.groupby("canal"):
    cm=(g.idx_baja-g.idx_alta).sum(); bajas=g.cancelado.sum(); churn=bajas/cm; arpu=g.plan_usd.mean(); cac=g.cac_usd.mean()
    ltv=arpu*GM/churn; rows.append(dict(canal=ch,clientes=len(g),arpu=arpu,cac=cac,churn=churn,ltv=ltv,ltv_cac=ltv/cac,payback_m=cac/(arpu*GM),vida_m=1/churn,gasto=g.cac_usd.sum()))
cs=pd.DataFrame(rows).sort_values("ltv_cac",ascending=False)
tot=cs.gasto.sum(); cs["pct_gasto"]=cs.gasto/tot; cs["pct_clientes"]=cs.clientes/cs.clientes.sum()
k=dict(mrr_fin=float(mrr[-1]),mrr_ini=float(mrr[0]),mrr_12=float(mrr[11]),crec_12m=float(mrr[-1]/mrr[11]-1),clientes=int(act[-1]),churn=float(d.cancelado.sum()/(d.idx_baja-d.idx_alta).sum()),
 ltv_cac=float((d.plan_usd.mean()*GM/(d.cancelado.sum()/(d.idx_baja-d.idx_alta).sum()))/d.cac_usd.mean()),gm=GM)
con=sqlite3.connect(":memory:"); d.to_sql("s",con,index=False)
q=pd.read_sql("select canal,count(*) n,sum(cancelado) b from s group by canal order by canal",con); p=cs.sort_values("canal")
assert (q.n.values==p.clientes.values).all(); print("SQL == pandas OK")
ts.to_csv("analysis/mrr_mensual.csv",index=False); cs.to_csv("analysis/canales.csv",index=False); json.dump(k,open("analysis/kpis.json","w"),indent=1)
print(k); print(cs.round(2).to_string())
