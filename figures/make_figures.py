# Figures for "Least starting bounds for sqrt 3 in Archimedes' circle measurement".
import math, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, FancyBboxPatch
INK="#103449"; TEAL="#006862"; AMBER="#c2780a"; SOFT="#6b7f8e"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":INK})
out=pathlib.Path(__file__).parent

# Figure 1: inner and outer polygons squeezing the circle
fig,axs=plt.subplots(1,3,figsize=(9,3.4),dpi=160)
for ax,n in zip(axs,(6,12,24)):
    ax.add_patch(Circle((0,0),1,fill=False,color=INK,lw=1.4))
    inner=[(math.cos(2*math.pi*k/n+math.pi/n),math.sin(2*math.pi*k/n+math.pi/n)) for k in range(n)]
    R=1/math.cos(math.pi/n)
    outer=[(R*math.cos(2*math.pi*k/n),R*math.sin(2*math.pi*k/n)) for k in range(n)]
    ax.add_patch(Polygon(outer,closed=True,fill=False,color=AMBER,lw=1.2))
    ax.add_patch(Polygon(inner,closed=True,fill=False,color=TEAL,lw=1.2))
    ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.2,1.2); ax.set_aspect("equal"); ax.axis("off")
    lo=n*math.sin(math.pi/n); hi=n*math.tan(math.pi/n)
    ax.set_title(f"{n} sides\n{lo:.4f} < π < {hi:.4f}",fontsize=10)
fig.suptitle("Archimedes doubles 6 → 12 → 24 → 48 → 96 sides; inner polygon (teal) and outer polygon (amber)",fontsize=10,color=INK)
fig.tight_layout(); fig.savefig(out/"fig1_polygons.png"); plt.close(fig)

# Figure 2: the denominators along the inner-polygon chain
fig,ax=plt.subplots(figsize=(9,3.6),dpi=160); ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,4)
def box(x,y,t,c):
    ax.add_patch(FancyBboxPatch((x-0.85,y-0.32),1.7,0.64,boxstyle="round,pad=0.02",fc="white",ec=c,lw=1.6))
    ax.text(x,y,t,ha="center",va="center",fontsize=11,color=c,fontweight="bold")
def arrow(x0,x1,y,c): ax.annotate("",(x1-0.9,y),(x0+0.9,y),arrowprops=dict(arrowstyle="->",color=c,lw=1.4))
ax.text(0.1,3.6,"Recorded: start above √3 with 1351/780, denominators 780 → 240 → 66",fontsize=10,color=INK)
for x,t in ((1.5,"1351/780"),(4.5,"1823/240"),(7.5,"1007/66")): box(x,2.9,t,INK)
arrow(1.5,4.5,2.9,INK); arrow(4.5,7.5,2.9,INK)
ax.text(0.1,1.75,"Allow ninths in the first step: start with 362/209 (362² − 3·209² = 1) and rejoin at 1007/66",fontsize=10,color=TEAL)
for x,t in ((1.5,"362/209"),(4.5,"752/99"),(7.5,"1007/66")): box(x,1.05,t,TEAL)
arrow(1.5,4.5,1.05,TEAL); arrow(4.5,7.5,1.05,TEAL)
ax.text(8.6,2.9,"→ π > 3 10/71",va="center",fontsize=10,color=INK); ax.text(8.6,1.05,"→ π > 3 10/71",va="center",fontsize=10,color=TEAL)
ax.text(0.1,0.2,"Under the note's rounding rules 780 is the least possible start; one rule change lowers it to 209.",fontsize=9,color=SOFT)
fig.tight_layout(); fig.savefig(out/"fig2_chains.png"); plt.close(fig)
print("ok")
