import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon
import numpy as np
fig,ax=plt.subplots(figsize=(8,4.55))
fig.subplots_adjust(left=.025,right=.99,bottom=.04,top=.97)
ax.set(aspect='equal',xlim=(-1.12,2.64),ylim=(-1.13,1.13))
ax.axis('off')
ink='#173444'
ax.add_patch(Circle((0,0),1,fc='#e1f5f2',ec='#087973',lw=2))
for h in [True,False]:
 (ax.axhline if h else ax.axvline)(0, color='#9eb5b8',lw=.8,zorder=0 if False else 2,**({'xmax':.57} if h else {}))
pts=np.array([[2/3,0],[.4,8/15],[0,2/3]])
ax.add_patch(Polygon(pts,ec='#a53e1d',fc='#fa9c62',lw=1.5,zorder=3))
ax.scatter(*pts.T,color='#a53e1d',s=28,zorder=4)
ax.scatter([-1],[0],color=ink,s=42,zorder=5)
ax.text(-.92,.065,'−1',fontsize=10,color=ink)
ax.text(.65,-.15,'⅔',fontsize=12,color=ink)
ax.text(.04,.72,'⅔',fontsize=12,color=ink)
ax.text(1.15,.79,'Six identities',fontsize=16,weight='bold',color=ink)
ax.text(1.15,.54,'Existing mixtures',fontsize=12,weight='bold',color='#a53e1d')
ax.text(1.15,.43,'Three projected points\nspan the orange triangle.',fontsize=10.5,va='top',color=ink)
ax.text(1.15,.05,'Possible profiles',fontsize=12,weight='bold',color='#087973')
ax.text(1.15,-.06,'The occupied space\nallows the entire disk.',fontsize=10.5,va='top',color=ink)
ax.text(1.15,-.45,'One outside profile',fontsize=12,weight='bold',color=ink)
ax.text(1.15,-.56,'The dark point lies beyond\nevery existing mixture.',fontsize=10.5,va='top',color=ink)
plt.savefig('profile_disk.png',dpi=170)
