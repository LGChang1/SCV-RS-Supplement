"""Rebuild the four supplement figures from the repository CSV files."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
REPO = Path(__file__).resolve().parents[1]

def rows(name):
    with (REPO / "data" / (name + ".csv")).open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        next(reader)
        return list(reader)


DARK = "#162d3c"
TEAL = "#006f72"
NAVY = "#324f78"
AMBER = "#985215"
GRAY = "#526975"
GRID = "#dfe8e9"
figdir=REPO/"figures"

def config():
    figdir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["Open Sans","DejaVu Sans"],"font.size":12,"axes.labelcolor":GRAY,
                         "axes.edgecolor":GRID,"axes.labelsize":11,"text.color":DARK,
                         "xtick.color":GRAY,"ytick.color":DARK,"figure.facecolor":"white",
                         "axes.facecolor":"white","savefig.facecolor":"white"})

def save(fig, name):
    fig.savefig(figdir/(name+".png"), dpi=170, bbox_inches=None,
                metadata={"Software":"Matplotlib","Title":name.replace("-"," ").title()})
    plt.close(fig)

def base(ax, axis):
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis=axis, color=GRID, lw=0.9)
    ax.tick_params(length=0, pad=7)

def labels(fig, title, subtitle):
    fig.text(.055,.935,title,fontsize=19,weight="semibold",ha="left",va="top")
    fig.text(.055,.855,subtitle,fontsize=11,color=GRAY,ha="left",va="top")

def controls():
    fig,ax=plt.subplots(figsize=(9.4,5.5))
    labels(fig, "PCSC under matched counterfactual training", "RRSIS-D  ·  Difference between the two verifier designs: 12.1 percentage points")
    fig.subplots_adjust(left=.25,right=.94,top=.72,bottom=.23)
    base(ax,"x")
    data = {(r[0],r[1]):float(r[3]) for r in rows("matched_supervision")}
    names=["GSVA","RAS","RSRefSeg2","Holistic Verifier","SCV-RS"]
    ys=[4.3,3.25,2.2,.7,-.35]
    ax.axhline(1.48,c=GRID,lw=1)
    for name,y in zip(names,ys):
        if (name,"No") in data:
            early=data[name,"No"]
            ax.plot([early,data[name,"Yes"]],[y,y],lw=2,c="#9eB7B7",zorder=2)
            ax.scatter([early],[y],s=68,facecolor="white",edgecolor=GRAY,linewidth=1.6,zorder=3)
            ax.text(early-.55,y,f"{early:.1f}",ha="right",va="center",fontsize=10,color=GRAY)
        late=data[name,"Yes"]
        ax.scatter([late],[y],s=73,color=TEAL,zorder=3)
        ax.text(late+.55,y,f"{late:.1f}",ha="left",va="center",fontsize=10,weight="semibold",color=TEAL)
    ax.set_yticks(ys,names)
    ax.set_xlim(37,70); ax.set_xticks([40,45,50,55,60,65,70])
    ax.set_ylim(-.86,4.85); ax.set_xlabel("PCSC (%)",labelpad=9)
    handles=[Line2D([],[],linestyle="None",marker="o",mec=GRAY,mfc="white",mew=1.5,ms=7,label="Original external baseline"),
             Line2D([],[],linestyle="None",marker="o",color=TEAL,ms=7,label="With matched CF training")]
    fig.legend(handles=handles,loc="lower left",bbox_to_anchor=(.05,.045),frameon=False,ncol=2,fontsize=10,handletextpad=.35)
    save(fig,"matched-supervision")

def alternatives():
    fig,ax=plt.subplots(figsize=(9.4,4.6))
    labels(fig,"When the edit has a valid new target","300 manually verified queries  ·  Each segment shows the share of all 300 cases")
    fig.subplots_adjust(left=.225,right=.95,top=.69,bottom=.30)
    base(ax,"x")
    t=rows("valid_alternatives")
    names=[r[0] for r in t]
    colors=[TEAL,"#3e5c83","#b66328","#d8e3e3"]
    legends=["Correct new target","Retained original","Other wrong target","Rejected"]
    for j,row in enumerate(t):
        start=0
        for k,c in enumerate(colors):
            share=float(row[k+6])
            ax.barh(2-j,share,left=start,color=c,height=.56,edgecolor="white",lw=1)
            ax.text(start+share/2,2-j,f"{int(share)}%",ha="center",va="center",fontsize=10,
                    color=DARK if k==3 else "white",weight="semibold")
            start+=share
    ax.set_yticks([2,1,0],names)
    ax.set_ylim(-.5,2.5); ax.set_xlim(0,100); ax.set_xticks([0,25,50,75,100])
    ax.set_xlabel("Share of the valid-alternative subset (%)",labelpad=9)
    handles=[Line2D([],[],marker="s",linestyle="None",ms=8,color=c,label=label) for c,label in zip(colors,legends)]
    fig.legend(handles=handles,loc="lower left",bbox_to_anchor=(.045,.045),frameon=False,ncol=4,columnspacing=1.0,fontsize=9.8,handletextpad=.25)
    save(fig,"alternative-outcomes")

def thresholds():
    fig,ax=plt.subplots(figsize=(9.4,5.1))
    labels(fig,"Rejection threshold and test-set performance","RRSIS-D  ·  The vertical line marks 0.85, selected on validation")
    fig.subplots_adjust(left=.108,right=.91,top=.78,bottom=.20)
    base(ax,"y")
    t=[[float(v) for v in r] for r in rows("threshold_sweep")]
    xs=[r[0] for r in t]
    ax.axvline(.85,c="#819091",lw=1.35,ls=(0,(3,3)))
    for k,(label,c,mark,ls) in enumerate([("Pr@0.5",NAVY,"s","-"),("PCSC",TEAL,"o","-"),("IQR",AMBER,"^","--")],1):
        ys=[r[k] for r in t]
        ax.plot(xs,ys,c=c,marker=mark,lw=2.1,ls=ls,ms=6)
        ax.text(.954,ys[-1],label,color=c,weight="semibold",fontsize=10,va="center")
    ax.set_xlim(.691,.962); ax.set_xticks([.70,.75,.80,.85,.90,.95],[f"{x:.2f}" for x in [.70,.75,.80,.85,.90,.95]])
    ax.set_ylim(50,94); ax.set_yticks([50,60,70,80,90]); ax.set_ylabel("Score (%)",labelpad=9)
    ax.set_xlabel("Decision threshold",labelpad=8)
    save(fig,"threshold-sweep")

def tradeoffs():
    fig,ax=plt.subplots(figsize=(9.4,5.6))
    labels(fig,"Standard segmentation versus rejection","RRSIS-D  ·  SCV-RS at five thresholds with external methods at their reported settings")
    fig.subplots_adjust(left=.11,right=.92,top=.77,bottom=.25)
    base(ax,"both")
    sweep=[[float(v) for v in r] for r in rows("threshold_sweep")]
    ax.plot([a[1] for a in sweep],[a[3] for a in sweep],color=TEAL,lw=2.1,zorder=3)
    for tau,pr,pcsc,iqr in sweep:
        ax.scatter(pr,iqr,s=67 if tau==.85 else 42,c=TEAL,marker="D" if tau==.85 else "o",zorder=4)
        ax.annotate(f"{tau:.2f}",(pr,iqr),xytext=(7,-2),textcoords="offset points",va="center",fontsize=9.3,color=TEAL)
    data={(r[0],r[1]):r for r in rows("matched_supervision")}
    for name in ["GSVA","RAS"]:
        for cf in ["No","Yes"]:
            r=data[name,cf]; px,py=float(r[2]),float(r[4])
            ax.scatter(px,py,marker="s",s=53,facecolor=NAVY if cf=="Yes" else "white",edgecolor=NAVY,lw=1.3,zorder=3)
            ax.annotate(name,(px,py),xytext=(6,-2),textcoords="offset points",color=NAVY,va="center",fontsize=9.3)
    ax.set_xlim(70.2,82.7);ax.set_ylim(50,94)
    ax.set_xticks([71,73,75,77,79,81]);ax.set_yticks([50,60,70,80,90])
    ax.set_xlabel("Pr@0.5 on original queries (%)",labelpad=8);ax.set_ylabel("IQR on impossible queries (%)",labelpad=7)
    handles=[Line2D([],[],marker="o",lw=2,ms=5,color=TEAL,label="SCV-RS threshold sweep"),
             Line2D([],[],marker="s",linestyle="None",ms=6,mfc="white",mec=NAVY,label="Original baseline"),
             Line2D([],[],marker="s",linestyle="None",ms=6,mfc=NAVY,mec=NAVY,label="Baseline with matched CF")]
    fig.legend(handles=handles,loc="lower left",bbox_to_anchor=(.05,.035),frameon=False,ncol=3,fontsize=9.5,handletextpad=.35,columnspacing=1.3)
    save(fig,"pr-iqr-tradeoff")


if __name__=="__main__":
    config()
    controls()
    alternatives()
    thresholds()
    tradeoffs()
