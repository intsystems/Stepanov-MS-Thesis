from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, FixedLocator

root = Path(__file__).resolve().parent
history = pd.read_csv(root.parent / '02_results/03_routers/history.csv')
selection = pd.read_csv(root.parent / '02_results/03_routers/selection.csv').set_index('model')
summary = pd.read_csv(root.parent / '02_results/03_routers/test_summary.csv').set_index('model')
lr = selection.loc[3,'lr']
epoch = int(selection.loc[3,'epoch'])
p = history[(history.model == 3) & np.isclose(history.lr, lr)].pivot(index='epoch',columns='split',values='kl')
before, after = summary.loc[[1,3],'kl']
gain = 100*(before-after)/before
assert p.index.tolist() == list(range(6)) and epoch == 4
assert np.isclose(before-after, summary.loc[3,'kl_gain'])
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.labelsize':10,'axes.titlesize':11,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'axes.edgecolor':'#46515b','axes.labelcolor':'#242c32','xtick.color':'#46515b','ytick.color':'#46515b'})
blue,orange,grey = '#24618E','#BA6938','#87919D'
fig, (a,b) = plt.subplots(1,2,figsize=(8.9,3.8),gridspec_kw={'width_ratios':[1.45,1]},layout='constrained')
for split,label,color in [('train','Обучение',blue),('validation','Валидация',orange)]:
    a.plot(p.index,p[split],marker='o',ms=4.5,lw=1.8,color=color,label=label,zorder=3)
a.axvline(epoch,ls='--',lw=0.9,color='#939BA4',zorder=0)
a.text(epoch+0.07,0.00625,'Выбранная\nэпоха',fontsize=8,color='#59626c',va='top')
a.set_title('Динамика обучения')
a.set_xlabel('Эпоха')
a.set_ylabel('Средняя KL до постериора, нат')
a.set_xticks(p.index)
a.set_ylim(0.00549,0.00631)
a.yaxis.set_major_locator(FixedLocator(np.arange(.0055,.00631,.0002)))
a.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:.4f}'.replace('.',',')))
a.grid(axis='y',color='#DDE2E6',lw=.8)
a.legend(loc='upper right',bbox_to_anchor=(0.79,.98),frameon=False,fontsize=9)
a.set_axisbelow(True)
b.bar([0,1],[before,after],width=.51,color=[grey,blue],zorder=3)
for i,v in enumerate([before,after]):
    b.text(i,v+.0001,f'{v:.7f}'.replace('.',','),ha='center',va='bottom',fontsize=9)
b.set_title('Отдельная тестовая выборка')
b.set_xticks([0,1],['До обучения','После обучения'],fontsize=9)
b.set_ylim(0,.0077)
b.set_xlim(-.58,1.58)
b.set_ylabel('Средняя KL до постериора, нат')
b.yaxis.set_major_locator(FixedLocator(np.arange(0,.0071,.002)))
b.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:.3f}'.replace('.',',')))
b.grid(axis='y',color='#DDE2E6',lw=.8)
b.set_axisbelow(True)
b.text(.5,.00729,('−'+f'{gain:.2f}'.replace('.',',')+'%'),color=blue,ha='center',va='center',fontsize=14,fontweight='bold')
for ext in ('png','pdf'):
    fig.savefig(root/f'kl_router_training.{ext}',dpi=300,bbox_inches='tight',facecolor='white')
print(p)
print(f'test: {before:.12f} -> {after:.12f}, {gain:.6f}%')
