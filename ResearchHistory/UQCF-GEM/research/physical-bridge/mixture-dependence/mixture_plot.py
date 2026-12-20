from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    from mixture_dependence import X,Y
import numpy as np
from matplotlib import pyplot as plt
A,B=[np.array([list(v) for v in V],float) for V in [X,Y]]
v=B[2]-B[1];v/=np.linalg.norm(v)
w=B[3]-B[1];w-=w@v*v;w/=np.linalg.norm(w)
B=B@np.array([v,w]).T
A=A@np.array([[1.,0,0],[0,0,1]]).T
weights=np.array([79810,12461,36026,56245])/92271
fig,axs=plt.subplots(1,2,figsize=(11,5.3))
fig.subplots_adjust(left=.06,right=.95,bottom=.19,top=.75,wspace=.25)
ink='#172F42'
fig.text(.045,.91,'The same two mixtures can be distinct in X and identical in Y',fontsize=17,weight='bold',color=ink)
fig.text(.045,.835,'Each dot marks a weighted mixture of the two states at the ends of its segment.',fontsize=12,color=ink)
for ax,U,title in zip(axs,[A,B],['X  /  Two distinct points','Planar Y  /  One shared point']):
    for j,col in [(0,'#007d74'),(2,'#b44929')]:
        pts=U[j:j+2]
        ax.plot(*pts.T,lw=2.8,c=col)
        ax.scatter(*pts.T,s=50,ec=col,fc='white',zorder=3,linewidth=2)
        loc=weights[j:j+2]@pts
        ax.scatter(*loc,s=130,ec='white',fc=col,zorder=5)
    if U is B:
        ax.scatter(*loc,s=84,fc=ink,ec='white',zorder=6)
    for i,pt in enumerate(U):
        ax.annotate(str(i+1),pt,xytext=(10 if pt[0]>U[:,0].mean() else -16,-4),textcoords='offset points',color=ink,weight='bold',fontsize=12)
    ax.set_title(title,color=ink,fontsize=13,weight='bold')
    ax.margins(.22);ax.axis('off')
fig.text(.045,.09,'Left: two coordinates suffice to show separation. Right: the full plane after projecting state 1 onto the face of states 2, 3 and 4.',fontsize=10,color=ink)
fig.text(.045,.046,'Section 4.22    /    Segment 1–2 weights: 79810 and 12461. Segment 3–4 weights: 36026 and 56245. Each total is 92271.',fontsize=10,color=ink)
fig.savefig('mixture_plot.png',dpi=155)
