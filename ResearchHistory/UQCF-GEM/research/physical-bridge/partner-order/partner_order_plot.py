import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    from partner_order import K,x,y,faces
order=[x]+sorted(faces)+sorted(K[x])
names=[s[0]+' '+s[1:] for s in order]
ink='#172F42'
fig=plt.figure(figsize=(11.4,7.4),facecolor='white')
ax=fig.add_axes([.085,.15,.51,.69])
ax.imshow([[int(j in K[i]) for j in order] for i in order],cmap=ListedColormap(['#bd4934','#b7e2db']),aspect='auto')
ax.set_xticks(range(22),names,rotation=90,fontsize=8)
ax.set_yticks(range(22),names,fontsize=8)
ax.tick_params(length=0,colors=ink)
for v in range(1,22):
    for line in (ax.axvline,ax.axhline):line(v-.5,color='white',lw=2 if v in (1,5) else .45)
for spine in ax.spines.values():spine.set_visible(False)
def label(x,y,s,size=12,weight='normal',color=ink):
    fig.text(x,y,s,fontsize=size,color=color,weight=weight,va='top')
label(.03,.962,'Symmetric compatibility, unequal sets of possible partners',19,'bold')
label(.03,.903,'Each square tests whether two patterns fit within one unit of total weight. Both axes use the same list.',11)
label(.64,.824,'475 compatible',16,'bold','#087760')
label(.64,.772,'9 incompatible',16,'bold','#bd4934')
label(.64,.685,'Partners among 22 candidates',12,'bold')
for i,(a,b) in enumerate([('Full X pattern','17'),('Each X triple','21'),('X pairs and all Y patterns','22')]):
    label(.64,.627-.058*i,a,11)
    label(.928,.627-.058*i,b,12,'bold')
label(.64,.423,'How to read the matrix',12,'bold')
label(.64,.37,'X 123 means the X-sector differences\namong states 1, 2 and 3. They fit with\nY 1234 but cannot fit with X 1234.\n\nSwapping row and column leaves\nevery result unchanged.',11)
label(.03,.049,'Revision 28  /  Section 4.21      •      Candidate patterns include self-comparisons. No temporal sequence is assumed.',9)
fig.savefig('partner_order.png',dpi=160)
