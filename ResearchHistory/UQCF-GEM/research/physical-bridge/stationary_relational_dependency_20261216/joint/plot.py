"""Rebuild map.svg with Matplotlib and NumPy."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import numpy as np
from pathlib import Path

a=8/67
b=1-a
low=2*a*b
high=2*a
p=low+(high-low)*np.sin(np.linspace(0,np.pi/2,201))**2
d=p/2
boundary=np.sqrt(np.maximum(0,d-a*b))
native=np.sqrt(np.maximum(0,(b-d)*(a-d)))
plt.rcParams.update({"font.family":"DejaVu Sans","svg.fonttype":"none","svg.hashsalt":"qubit-joint","font.size":11})
fig=plt.figure(figsize=(11,7.3),facecolor="white")
ax=fig.add_axes((.107,.275,.836,.525))
ink="#142e45"
palette=["#e5ecf1","#95d9c9","#ffd283","#48509a"]
def band(y1,y2,i):
    ax.fill_between(p,y1,y2,where=y2>=y1,interpolate=True,facecolor=palette[i],lw=0)
band(np.minimum(boundary,native),np.maximum(boundary,native),0)
band(np.zeros_like(p),np.minimum(boundary,native),1)
band(np.maximum(boundary,native),d,2)
band(native,boundary,3)
ax.plot(p,d,color=ink,lw=1.1)
ax.plot(p,boundary,color="#164e5a",lw=1.6)
ax.plot(p,native,color="#723911",lw=1.6)
ax.plot(.238,.05,'o',color='white',markeredgecolor=ink,mew=1.3,ms=8)
ax.annotate("Example",xy=(.23778,.050),xytext=(.235,.059),color="white",
            arrowprops=dict(arrowstyle='-',color='white',lw=1.1),weight='bold',ha='center')
ax.text(.212,.079,"Neither forced",color=ink,weight="bold",ha="left")
ax.text(.224,.026,"No product in any split",color=ink,ha="center",weight="bold")
ax.text(.224,.101,"Original groups entangled",color=ink,ha="center",weight="bold")
ax.text(.236,.073,"Both",color="white",ha="center",weight="bold")
ax.set_xlim(low,high)
ax.set_ylim(0,.121)
ax.set_xticks([low,.215,.22,.225,.23,.235,high],["0.21029","0.215","0.220","0.225","0.230","0.235","0.23881"])
ax.tick_params(colors=ink,labelsize=10)
ax.set_xlabel("Weight in the intrinsic plane  p",labelpad=9,color=ink)
ax.set_ylabel("Half the eigenvalue gap  Z",labelpad=8,color=ink)
for spine in ["top","right"]:
    ax.spines[spine].set_visible(False)
for spine in ["bottom","left"]:
    ax.spines[spine].set_color(ink)
fig.text(.065,.92,"When do two distinctions force correlation?",fontsize=21,weight="bold",color=ink)
fig.text(.065,.857,"The rightmost part of the allowed region for the 33-site model",fontsize=13,color="#486073")
fig.text(.065,.144,"The rising curve bounds the region with no product in any two-qubit split (below).",color=ink,fontsize=11.3)
fig.text(.065,.106,"The falling curve bounds entanglement in the original groups (above). Each test is strict.",color=ink,fontsize=11.3)
fig.text(.065,.050,"For smaller p neither conclusion is forced. Values above the sloping top edge are infeasible.",color="#486073",fontsize=10.7)
fig.savefig(Path(__file__).with_name("map.svg"),metadata={"Date":None})
