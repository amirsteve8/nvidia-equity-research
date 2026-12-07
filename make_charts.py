import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Arial','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':10,'axes.titleweight':'bold','axes.titlelocation':'left'})
NAVY='#1f4e8c'; GREEN='#76b900'; GRAY='#8a94a6'; RED='#c0392b'; ORANGE='#e08a1e'
Y=['FY22','FY23','FY24','FY25','FY26']
rev=[26914,26974,60922,130497,215938]; ni=[9752,4368,29760,72880,120067]; fcf=[8132,3808,27021,60853,96676]
gm=[64.9,56.9,72.7,75.0,71.1]; om=[37.3,15.7,54.1,62.4,60.4]; nm=[36.2,16.2,48.9,55.9,55.6]
cur=[6.65,3.52,4.17,4.44,3.91]; quick=[6.05,2.73,3.67,3.88,3.24]; dc=[29.1,33.1,18.4,9.6,5.1]
roe=[36.7,19.8,69.2,91.9,76.3]; roa=[22.1,10.6,45.3,65.3,58.1]; tat=[0.61,0.66,0.93,1.17,1.04]; dio=[101,162,116,113,125]
pe=[59.1,116.5,51.0,48.4,38.2]; ev=[49.9,86.4,43.0,41.4,33.7]; mb=[21.4,22.7,34.9,43.9,28.9]
def save(f,n): f.tight_layout(); f.savefig(f'charts/{n}.png',dpi=220); plt.close(f)
import numpy as np; x=np.arange(5)
f,a=plt.subplots(figsize=(4.2,2.5)); w=0.27
a.bar(x-w,[v/1000 for v in rev],w,color=NAVY,label='Revenue'); a.bar(x,[v/1000 for v in ni],w,color=GREEN,label='Net income'); a.bar(x+w,[v/1000 for v in fcf],w,color=GRAY,label='Free cash flow')
a.set_xticks(x,Y); a.set_ylabel('$ billions'); a.set_title('Revenue grew 8x in four years (68% CAGR)'); a.legend(frameon=False,fontsize=7.5,loc='upper left')
for i,v in enumerate(rev): a.text(i-w,v/1000+3,f'{v/1000:.0f}',ha='center',fontsize=6.5)
save(f,'c1_growth')
f,a=plt.subplots(figsize=(4.2,2.5))
for d,c,l in ((gm,NAVY,'Gross'),(om,GREEN,'Operating'),(nm,ORANGE,'Net')): a.plot(Y,d,marker='o',color=c,label=l,lw=2)
a.set_ylabel('% of revenue'); a.set_title('Profitability: margins tripled after FY23'); a.legend(frameon=False,fontsize=7.5); a.set_ylim(0,85)
a.annotate('FY23: crypto/gaming\nslump + $1.35B Arm fee',(1,15.7),(1.4,4),fontsize=6.5,arrowprops=dict(arrowstyle='->',lw=.6))
save(f,'c2_margins')
f,a=plt.subplots(figsize=(4.2,2.5)); a2=a.twinx(); a2.spines['top'].set_visible(False)
a.plot(Y,cur,marker='o',color=NAVY,lw=2,label='Current ratio'); a.plot(Y,quick,marker='s',color=GRAY,lw=2,label='Quick ratio')
a2.bar(Y,dc,color=GREEN,alpha=.35,label='Debt/capital (%)'); a.set_zorder(a2.get_zorder()+1); a.patch.set_visible(False)
a.set_ylabel('times'); a2.set_ylabel('debt/capital %'); a.set_title('Liquidity strong; leverage nearly gone')
h1,l1=a.get_legend_handles_labels(); h2,l2=a2.get_legend_handles_labels(); a.legend(h1+h2,l1+l2,frameon=False,fontsize=7,loc='upper right')
save(f,'c3_liquidity')
f,a=plt.subplots(figsize=(4.2,2.5)); a2=a.twinx(); a2.spines['top'].set_visible(False)
a.plot(Y,roe,marker='o',color=NAVY,lw=2,label='ROE %'); a.plot(Y,roa,marker='o',color=GREEN,lw=2,label='ROA %')
a2.plot(Y,tat,marker='^',color=ORANGE,lw=1.5,ls='--',label='Asset turnover (x)')
a.set_ylabel('%'); a2.set_ylabel('times'); a2.set_ylim(0,1.4); a.set_title('Returns & asset use peaked in FY25')
h1,l1=a.get_legend_handles_labels(); h2,l2=a2.get_legend_handles_labels(); a.legend(h1+h2,l1+l2,frameon=False,fontsize=7,loc='upper left')
save(f,'c4_returns')
f,a=plt.subplots(figsize=(4.2,2.5))
a.plot(Y,pe,marker='o',color=NAVY,lw=2,label='P/E'); a.plot(Y,ev,marker='o',color=GREEN,lw=2,label='EV/EBITDA'); a.plot(Y,mb,marker='o',color=GRAY,lw=2,label='Market/book')
a.set_title('Market value: earnings grew faster than price'); a.set_ylabel('times'); a.legend(frameon=False,fontsize=7.5)
save(f,'c5_market')
f,a=plt.subplots(figsize=(4.2,2.5)); lab=['Gross\nmargin','Operating\nmargin','Net\nmargin','ROA','ROE']
d={'NVDA FY26':[71.1,60.4,55.6,58.1,76.3],'AMD FY25':[50.0,10.8,12.5,5.6,6.9],'AVGO FY25':[77.3,41.3,36.2,13.5,28.4]}
for i,(k,c) in enumerate(zip(d,(GREEN,RED,NAVY))): a.bar(np.arange(5)+(i-1)*0.27,d[k],0.27,color=c,label=k)
a.set_xticks(np.arange(5),lab,fontsize=7.5); a.set_ylabel('%'); a.set_title('Peers: NVDA leads on margins and returns'); a.legend(frameon=False,fontsize=7)
save(f,'c6_peers')
