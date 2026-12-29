"""Datos SINTÉTICOS de una startup de suscripción ficticia ("Kuri", plataforma de cursos por suscripción). Semilla fija."""
import numpy as np, pandas as pd
rng=np.random.default_rng(808)
CH={"Orgánico":dict(cac=14,churn=.030,w=.30),"Referidos":dict(cac=26,churn=.026,w=.14),"Alianzas":dict(cac=62,churn=.045,w=.16),"Pauta digital":dict(cac=165,churn=.090,w=.40)}
months=pd.period_range("2024-01","2025-12",freq="M"); rows=[]; cid=0
for i,m in enumerate(months):
    n=int(120*1.055**i*rng.uniform(.92,1.08))
    for ch in rng.choice(list(CH),n,p=[v["w"] for v in CH.values()]):
        cid+=1; plan=rng.choice([19,29,49],p=[.35,.45,.20]); life=rng.geometric(CH[ch]["churn"]*rng.uniform(.8,1.2))
        end=i+life
        rows.append((cid,str(m),ch,plan,round(CH[ch]["cac"]*rng.uniform(.85,1.15),1),i,min(end,len(months)),int(end<len(months))))
pd.DataFrame(rows,columns=["cliente_id","mes_alta","canal","plan_usd","cac_usd","idx_alta","idx_baja","cancelado"]).to_csv("data/suscripciones.csv",index=False)
