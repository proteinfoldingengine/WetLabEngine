import matplotlib.pyplot as plt
from matplotlib.patches import Circle
fig,ax=plt.subplots(figsize=(8.6,3.6))
fig.subplots_adjust(0,0,1,1)
ax.set_xlim(0,8.6)
ax.set_ylim(0,3.6)
ax.set_aspect('equal')
ax.axis('off')
ink='#162f44'
teal='#08766e'
blue='#305c9b'
def label(x,y,t,n=11,c=ink,w='normal'):
    ax.text(x,y,t,size=n,color=c,ha='center',va='center',weight=w)
label(4.3,3.25,'Four pair differences fix all six states',16,w='bold')
label(4.3,2.88,'One of nine minimum choices. Each solid line alone permits alternatives.',10)
for x,ids,c in [(2.1,[1,3,6],teal),(6.5,[2,4,5],blue)]:
    nodes=[(x-1.12,1),(x,2.2),(x+1.12,1)]
    ax.plot(*zip(nodes[0],nodes[2]),lw=1.7,color=c,ls=(0,(3,3)),zorder=1)
    ax.plot(*zip(*nodes),lw=3,color=c,zorder=1)
    for (u,v),i in zip(nodes,ids):
        ax.add_patch(Circle((u,v),.245,fc=c,ec='white',lw=1.7,zorder=2))
        label(u,v,str(i),13,'white','bold')
    label(x,1.25,'implied',9,c)
label(4.3,.36,'Every minimum choice gives the same two groups. No link between groups is required.',10)
plt.savefig('overlap_groups.png',dpi=160)
