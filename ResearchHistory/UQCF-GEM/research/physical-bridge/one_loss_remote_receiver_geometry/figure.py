"""Draw the measured overlaps and the exact constrained width law."""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def draw(ax,overlaps,title):
    positions={'H':(.5,.78),'A':(.13,.15),'B':(.87,.15)}
    navy='#163d55';teal='#007c73';orange='#b15623'
    for (left,right),k in zip([('H','A'),('H','B'),('A','B')],overlaps):
        x,y=positions[left];u,v=positions[right]
        if k:
            ax.plot([x,u],[y,v],color=teal if left=='A' else navy,lw=1.3+k,zorder=0)
            dx,dy=((0,-.045) if left=='A' else ((-.045,.022) if right=='A' else (.045,.022)))
            ax.text((x+u)/2+dx,(y+v)/2+dy,str(k),ha='center',va='center',fontsize=13,
                    color=teal if left=='A' else navy,bbox=dict(facecolor='white',edgecolor='none',pad=.8))
    for n,(x,y) in positions.items():
        ax.scatter(x,y,s=570,c=orange if n=='H' else navy,zorder=2)
        ax.text(x,y,n,ha='center',va='center',color='white',weight='bold',fontsize=12)
    ax.set_title(title,fontsize=13,color=navy,pad=4);ax.set(xlim=(0,1),ylim=(-.04,.98),aspect='equal')
    ax.axis('off')

def main(results):
    s=json.loads((results/'summary.json').read_text())
    fig,axes=plt.subplots(1,3,figsize=(11,3.35),gridspec_kw={'width_ratios':[1,1,1.35]})
    draw(axes[0],s['witness']['uncut_pairs'],'Loss withheld')
    draw(axes[1],s['witness']['cut_pairs'],'Loss allowed')
    ax=axes[2];m=3;k=list(range(3*m+1))
    for vals,color,label,marker in [([5*m+abs(j-m) for j in k],'#007c73','Withheld','o'),
                                    ([6*m+j for j in k],'#b15623','Allowed','s')]:
        ax.plot(k,vals,'-',color=color,linewidth=1.5,marker=marker,ms=3,label=label)
        i=vals.index(min(vals));ax.scatter(k[i],vals[i],s=65,marker=marker,color=color)
    ax.set_title('Scaled family, m = 3',fontsize=13,color='#163d55')
    ax.set_xlabel('Labels shared by A and B',fontsize=9);ax.set_ylabel('Minimum active labels',fontsize=9)
    ax.set_xticks([0,3,6,9]);ax.set_yticks([15,18,21,24,27]);ax.legend(frameon=False,fontsize=8)
    ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.2);ax.tick_params(labelsize=9)
    fig.subplots_adjust(left=.035,right=.98,bottom=.22,top=.86,wspace=.28)
    fig.text(.04,.065,'Edges count shared labels at the two verified endpoints of the 24-site replay.',fontsize=9,color='#163d55')
    fig.savefig(results/'receiver_geometry.png',bbox_inches='tight',dpi=170)
    plt.close(fig)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('results',type=Path);main(p.parse_args().results)
