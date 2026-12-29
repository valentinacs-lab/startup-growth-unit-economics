"""Dashboard 08. Datos FICTICIOS (startup inventada). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); ts=pd.read_csv("analysis/mrr_mensual.csv"); cs=pd.read_csv("analysis/canales.csv").sort_values("ltv_cac")
pz=cs[cs.canal=="Pauta digital"].iloc[0]
fig,bg=new()
header(bg,"08 · Startup Growth & Unit Economics",f"La pauta digital gasta el {pz.pct_gasto*100:.0f}% de la adquisición y devuelve solo {pz.ltv_cac:.1f}×".replace(".",","),
 "Startup de suscripción (ficticia) · 3.627 clientes activos · 2024–2025 · datos sintéticos, ver README")
kpis(bg,[("MRR dic-2025",f"${k['mrr_fin']/1e3:.0f} K","USD por mes",BLUE),("Crecimiento del MRR (12 meses)",f"+{k['crec_12m']*100:.0f}%",f"desde ${k['mrr_12']/1e3:.0f} K en dic-2024",TEAL),
 ("Churn mensual",f"{k['churn']*100:.1f}%",f"vida media ≈ {1/k['churn']:.0f} meses",AMB),("LTV/CAC total",f"{k['ltv_cac']:.1f}×","promedia canales muy distintos",AMB)])
ax=panel(fig,bg,60,370,1000,530,"MRR mensual (USD miles)","Crecimiento sostenido: el problema no es cuánto crece, sino con qué canal",pad=(60,86,40,60))
x=np.arange(len(ts)); ax.fill_between(x,ts.mrr/1e3,color=BLUE,alpha=.18); ax.plot(x,ts.mrr/1e3,color=BLUE,lw=3.4)
ax.set_xticks([0,5,11,17,23]); ax.set_xticklabels(["ene-24","jun-24","dic-24","jun-25","dic-25"]); ax.set_yticks([0,50,100]); ax.set_yticklabels(["0","50","100"]); ax.set_ylim(0,120); grid(ax)
note(ax,(23,ts.mrr.iloc[-1]/1e3),(13.3,100),f"${ts.mrr.iloc[-1]/1e3:.0f} K en dic-2025",TEAL)
ax=panel(fig,bg,1084,370,776,530,"LTV/CAC por canal de adquisición","Referencia común: ≥ 3×. Entre paréntesis, % del gasto de adquisición",pad=(180,86,150,34))
ax.barh(cs.canal,cs.ltv_cac,color=[RED if v<3 else (AMB if v<10 else TEAL) for v in cs.ltv_cac],height=.55)
for i,(v,g) in enumerate(zip(cs.ltv_cac,cs.pct_gasto)): ax.text(v+1,i,f"{v:.1f}×  ({g*100:.0f}%)".replace(".",","),va="center",color=TXT,fontsize=13,fontweight="bold")
ax.axvline(3,color=MUT,lw=1.4,ls="--"); ax.text(3.6,-.62,"3×",color=MUT,fontsize=12); ax.set_xlim(0,85); ax.set_xticks([]); ax.tick_params(labelsize=13,colors=TXT)
strip(bg,"Qué haría",f"1) Recortar o rediseñar la pauta (payback de {pz.payback_m:.0f} meses y vida media de {pz.vida_m:.0f}).   2) Reasignar a referidos y alianzas.   3) Reducir el churn.".replace("payback de 7.0","payback de 7"))
footer(bg,"Datos sintéticos (data/generate_data.py, semilla fija). CAC y churn por canal son supuestos declarados; margen bruto 80% supuesto. LTV = ARPU × margen / churn.")
fig.savefig("dashboard/startup_dashboard.png",dpi=100,facecolor=BG)
