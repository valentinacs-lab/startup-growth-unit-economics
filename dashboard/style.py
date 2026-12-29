"""Sistema de diseño v2 para los dashboards del portafolio (oscuro refinado, 1920x1080, una sola pantalla).
Reglas: una pantalla · 7 elementos (4 KPIs + 2 gráficos + 1 recomendación) · título = conclusión · hallazgo anotado sobre el gráfico ·
color con significado (azul neutro, ámbar atención, rojo alerta, verde meta) · mucho espacio en blanco."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
for f in fm.findSystemFonts():
    if "/inter/Inter-" in f or "Inter[" in f: fm.fontManager.addfont(f)
plt.rcParams["font.family"]="Inter"
W,H=1920,1080
BG,CARD,LINE="#0B111C","#111A2B","#1E2B42"; TXT,MUT,DIM="#EAF0FA","#93A4C0","#5E708F"
BLUE,TEAL,AMB,RED="#5AA2FF","#35D3B8","#F5B942","#FF6B81"
import re
def es(t): return re.sub(r"(\d)\.(\d{1,2})(?!\d)",r"\1,\2",t)   # decimales con coma (formato es-CO)
def new():
    fig=plt.figure(figsize=(W/100,H/100),dpi=100,facecolor=BG)
    bg=fig.add_axes([0,0,1,1]); bg.set_xlim(0,W); bg.set_ylim(H,0); bg.axis("off"); return fig,bg
def _box(bg,x,y,w,h,fc=CARD,ec=LINE,r=14):
    bg.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=fc,ec=ec,lw=1.2))
def header(bg,eyebrow,title,sub):
    bg.text(60,52,es(eyebrow).upper(),fontsize=12,color=BLUE,fontweight="bold",va="center")
    bg.text(60,100,es(title),fontsize=31,color=TXT,fontweight="bold",va="center")
    bg.text(60,148,es(sub),fontsize=13.5,color=MUT,va="center")
def kpis(bg,items,y=190,h=150):
    n=len(items); gap=24; w=(W-120-gap*(n-1))/n
    for i,(lab,val,delta,col) in enumerate(items):
        x=60+i*(w+gap); _box(bg,x,y,w,h)
        bg.text(x+28,y+34,lab.upper(),fontsize=11,color=MUT,fontweight="bold",va="center")
        bg.text(x+28,y+86,es(val),fontsize=36,color=TXT,fontweight="bold",va="center")
        bg.text(x+28,y+125,es(delta),fontsize=13,color=col,fontweight="bold",va="center")
def panel(fig,bg,x,y,w,h,title,sub=None,pad=(34,86,30,34)):
    _box(bg,x,y,w,h); bg.text(x+28,y+36,title,fontsize=16,color=TXT,fontweight="bold",va="center")
    if sub: bg.text(x+28,y+62,sub,fontsize=11.5,color=MUT,va="center")
    l,t,r,b=pad; ax=fig.add_axes([(x+l)/W,1-(y+h-b)/H,(w-l-r)/W,(h-t-b)/H]); ax.set_facecolor("none")
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(colors=MUT,length=0,labelsize=11.5); return ax
def note(ax,xy,xytext,text,color=AMB,ha="left"):
    ax.annotate(es(text),xy=xy,xytext=xytext,fontsize=12,color=TXT,ha=ha,va="center",fontweight="bold",
        arrowprops=dict(arrowstyle="-",color=color,lw=1.4),bbox=dict(boxstyle="round,pad=.5",fc="#1A2740",ec=color,lw=1.2))
def strip(bg,label,text,y=930,h=100):
    _box(bg,60,y,W-120,h,fc="#152238",ec="#27406B"); bg.text(92,y+h/2,label.upper(),fontsize=12,color=AMB,fontweight="bold",va="center")
    bg.text(300,y+h/2,es(text),fontsize=15,color=TXT,va="center")
def footer(bg,text): bg.text(60,1058,text,fontsize=10.5,color=DIM,va="center")
def grid(ax): ax.grid(axis="y",color="#1C2840",lw=1); ax.set_axisbelow(True)
