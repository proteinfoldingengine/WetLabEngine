import matplotlib.pyplot as plt
import numpy as np
rows=[line.split() for line in open('compensation.txt').readlines()[1:16]]
names=[a[0][0]+'–'+a[0][1] for a in rows]
gain=100*(np.array([float(a[1]) for a in rows])-1)
change=np.array([float(a[4]) for a in rows])
fig,(ax,bx)=plt.subplots(1,2,figsize=(9,5.9),gridspec_kw={'width_ratios':[1,1.2]})
fig.subplots_adjust(left=.084,right=.944,bottom=.10,top=.814,wspace=.22)
ink='#152d40'
fig.text(.036,.932,'The same 15 pairs, two ways to compare them',fontsize=16,weight='bold',color=ink)
fig.text(.036,.882,'Every distance grows. Ten pairs lose contrast against the original exclusion tests.',fontsize=11,color=ink)
y=np.arange(15)
for p in (ax,bx):
 p.spines[:].set_visible(False)
 p.set_ylim(14.65,-.7)
 p.tick_params(length=0,colors=ink,pad=5)
 p.grid(axis='x',color='#dde5ea',linewidth=.7)
 p.set_axisbelow(True)
 p.axvline(0,color=ink,lw=.9)
 p.set_yticks(y,names)
ax.barh(y,gain,color='#316698',height=.6)
ax.set_xlim(0,16.4)
ax.set_xticks([0,5,10,15],['0','5%','10%','15%'])
ax.set_title('Change in trace distance',loc='left',fontsize=11,color=ink,weight='bold')
for i,v in enumerate(gain):ax.text(v+.2,i,f'{v:.2f}%',va='center',color=ink,fontsize=8)
bx.barh(y,change,color=['#ad482e' if v<0 else '#067468' for v in change],height=.6)
bx.set_xlim(-.036,.026)
bx.set_xticks([-.03,-.02,-.01,0,.01,.02])
bx.set_title('Change in exclusion contrast',loc='left',fontsize=11,color=ink,weight='bold')
for i,v in enumerate(change):bx.text(v+np.sign(v)*.0006,i,f'{v:+.4f}',va='center',ha='left' if v>0 else 'right',color=ink,fontsize=8)
fig.savefig('compensation.png',dpi=155)
