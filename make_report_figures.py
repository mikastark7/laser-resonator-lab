"""Original figures for the paper: replot stored profile results, show original camera frames,
and draw a conceptual optical path. No fits or numerical results are modified."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image
from matplotlib.patches import Rectangle, FancyArrowPatch, Arc
root=Path(__file__).resolve().parent
out=root/'figures'
out.mkdir(exist_ok=True)
inputs=root/'plot_inputs'
plt.rcParams.update({'font.size':9,'axes.titlesize':10,'axes.labelsize':9,'xtick.labelsize':8,'ytick.labelsize':8,'pdf.fonttype':42})
meta=pd.read_csv(inputs/'acquisition_metadata.csv')
fig,axs=plt.subplots(2,4,figsize=(7.2,3.05),layout='constrained')
for n,ax in enumerate(axs.flat):
    a=np.array(Image.open(inputs/'images'/meta.loc[meta.n==n,'filename'].iloc[0]))
    ax.imshow(a,cmap='gray',vmin=np.percentile(a,10),vmax=np.percentile(a,99.9),interpolation='nearest')
    ax.set_title(f'Nominal $n={n}$')
    ax.set_xticks([]);ax.set_yticks([])
fig.suptitle('Recorded transverse intensity patterns',fontsize=11)
fig.savefig(out/'TEM_camera_frames.pdf',dpi=240)
plt.close(fig)
df=pd.read_csv(inputs/'TEM_projected_profiles.csv')
fig,axs=plt.subplots(2,4,figsize=(7.2,3.75),layout='constrained',sharey=True)
for n,ax in enumerate(axs.flat):
    g=df[(df.n==n)&(df.axis==('x' if n==0 else 'u'))]
    x=g.t_px.to_numpy()
    if n==0: x=x-696.3787
    y=g.projection_counts.to_numpy(); scale=y.max()
    ax.plot(x,y/scale,color='#555555',lw=.6,alpha=.45)
    ax.plot(x,g.pure_fit_counts/scale,color='#136d9a',ls='--',lw=1.2,label='Pure HG')
    if n: ax.plot(x,g.mixture_fit_counts/scale,color='#b94a14',lw=1.25,label='Sum')
    ax.scatter(x[::5],(y/scale)[::5],s=6,c='#161616',zorder=5,label='Measured')
    ax.set_title(f'$n={n}$')
    ax.set_ylim(-.12,1.15); ax.grid(alpha=.13)
    ax.set_xticks([x for x in [-500,-250,0,250,500] if min(g.t_px-(696.3787 if n==0 else 0))<=x<=max(g.t_px-(696.3787 if n==0 else 0))])
    if n in (0,4): ax.set_ylabel('Signal / max')
    if n>=4: ax.set_xlabel('Position (px)')
handles,labels=axs[0,1].get_legend_handles_labels()
fig.legend([handles[2],handles[0],handles[1]],[labels[2],labels[0],labels[1]],loc='outside lower center',ncol=3,frameon=False)
fig.suptitle('Transverse intensity profiles',fontsize=11)
fig.savefig(out/'TEM_profiles_compact.pdf')
plt.close(fig)

fig,axs=plt.subplots(3,1,figsize=(7.2,2.9),layout='constrained')
def rect(ax,x,y,w,h,label,color):
    ax.add_patch(Rectangle((x,y),w,h,fc=color,ec='#263238',lw=.7))
    ax.text(x+w/2,y+h+.08,label,ha='center',va='bottom',fontsize=8)
def arrow(ax,x0,x1,y=.4,c='#c84c24',style='->'):
    ax.add_patch(FancyArrowPatch((x0,y),(x1,y),arrowstyle=style,color=c,mutation_scale=10,lw=1.3))
for j,ax in enumerate(axs):
    ax.set_xlim(0,12); ax.set_ylim(0,1.05); ax.axis('off')
    ax.text(0,.95,['(a) Calibration','(b) CW / TEM','(c) Passive\nQ-switching'][j],weight='bold',fontsize=9,va='top')
    rect(ax,2.4,.24,1.25,.35,'Pump diode','#fed7aa')
    if j==0:
        arrow(ax,3.7,8.1);rect(ax,8.2,.18,1.35,.48,'Power meter','#dce6f1')
        ax.text(5.8,.17,'808 nm (approx.)',ha='center',fontsize=8)
    else:
        arrow(ax,3.7,4.9)
        rect(ax,4.95,.18,.75,.48,'Nd:YAG','#c8e6c9')
        ax.plot([4.95,4.95],[.12,.72],color='#333',lw=1.8)
        if j==2: rect(ax,6.5,.19,.48,.46,'Cr:YAG','#efc2e3')
        ax.add_patch(Arc((8.07,.42),.6,.75,theta1=-85,theta2=85,lw=2,color='#263238'))
        ax.text(7.95,.91,'Output mirror',ha='center',fontsize=8)
        arrow(ax,5.75,8.05,.42,c='#264b7f',style='<->')
        arrow(ax,8.4,9.35,.42,c='#264b7f')
        rect(ax,9.58,.18,.3,.48,'Screen / meter' if j==1 else 'Screen','#e6e6e6')
        if j==1:
            ax.text(10.55,.39,'Camera\n(TEM)',ha='left',va='center',fontsize=8)
        else:
            ax.text(10.25,.39,'Photodiode\n+ scope',ha='left',va='center',fontsize=8)
        arrow(ax,9.91,10.19,.42,c='#777')
fig.savefig(out/'setup_schematic.pdf')
plt.close(fig)

# Condensed Appendix-C plot, using the saved relative fit and exactly the
# nominal parameter assumptions of Q_switching_analysis_final.ipynb.
r=pd.read_csv(inputs/'Q_repetition_final.csv')
m=pd.read_csv(inputs/'Q_model_fit.csv').iloc[0]
p=np.linspace(r.relative_power.min()-.003,r.relative_power.max()+.003,300)
B=p*r['B_nominal_d200_m-3_s-1'].iloc[-1]
def model(x,q):
    return 1/(1000*230e-6*np.log1p(.6*q/(x-q)))
q=m.q_fit; Bth=m.Bth_theory_m3inv_sinv
fig,ax=plt.subplots(figsize=(3.55,2.9),layout='constrained')
ax.fill_between(B/1e28,model(B*(200/300)**2,Bth),model(B*(200/100)**2,Bth),color='#d88a43',alpha=.2,label='Prediction: 100–300 µm')
ax.plot(B/1e28,model(B,Bth),color='#b94a14',ls='--',lw=1.3,label='Prediction: 200 µm')
ax.plot(B/1e28,model(p,q),color='#136d9a',lw=1.2,label='Effective fit')
ax.errorbar(r['B_nominal_d200_m-3_s-1']/1e28,r.repetition_kHz,yerr=r.u_repetition_kHz,fmt='o',ms=4,color='#222222',label='Measured')
ax.set(yscale='log',xlabel=r'Nominal $B$ at 200 µm ($10^{28}$ m$^{-3}$ s$^{-1}$)',ylabel='Repetition rate (kHz)',title='Nominal pumping-rate comparison',ylim=(1.2,850))
ax.grid(alpha=.15,which='both'); ax.legend(fontsize=7,loc='center right',framealpha=.95)
fig.savefig(out/'Q_repetition_vs_B_compact.pdf');plt.close(fig)

# Only the decompositions that are sufficiently constrained to compare.
c=pd.read_csv(inputs/'TEM_mode_coefficients.csv')
fig,ax=plt.subplots(figsize=(3.5,2.55),layout='constrained')
bottom=np.zeros(4)
colors=['#c6dceb','#93b5cb','#6595b4','#2f658c','#153e5a']
for k,color in enumerate(colors):
    heights=np.array([c.loc[(c.n==n)&(c.k==k),'fraction'].sum() for n in range(1,5)])
    ax.bar(np.arange(1,5),heights,bottom=bottom,color=color,edgecolor='white',linewidth=.6,label=f'$k={k}$')
    bottom+=heights
ax.set(xticks=range(1,5),xlabel='Nominal order $n$',ylabel='Fitted signal fraction',ylim=(0,1.03))
ax.legend(loc='upper center',bbox_to_anchor=(.5,1.16),ncol=5,frameon=False,fontsize=7,columnspacing=.85,handlelength=.9)
ax.set_title('Fitted modal contributions',pad=24)
fig.savefig(out/'TEM_weights_low_orders.pdf');plt.close(fig)

# Paired time-domain and frequency-domain diagnostics.
arrivals=pd.read_csv(inputs/'Q_pulse_arrivals.csv')
fig,axs=plt.subplots(2,2,figsize=(7.2,3.9),layout='constrained')
for j,current in enumerate([1.95,2.05]):
    raw=pd.read_csv(inputs/f'mes_{current:.2f}.csv')
    a=arrivals[np.isclose(arrivals.current_A,current)]
    det=a[a.origin=='detected']; mis=a[a.origin!='detected']
    t=raw['s'].to_numpy(); v=raw['Volts'].to_numpy()
    ax=axs[0,j]
    ax.plot(t*1e3,v*1e3,color='#426578',lw=.7,label='Recorded trace')
    ix=np.array([np.argmin(abs(t-u*1e-6)) for u in det.time_us])
    ax.scatter(det.time_us/1000,v[ix]*1e3,color='#154c79',s=14,zorder=3,label='Detected arrival')
    for ti in mis.time_us:
        ax.axvline(ti/1000,color='#c16b27',ls='--',lw=1)
    ax.set(xlabel='Time (ms)',ylabel='Detector voltage (mV)',
           title=f'{current:.2f} A: '+('regular arrivals' if j==0 else 'two three-cycle gaps'))
    ax.legend(loc='upper right',fontsize=7,framealpha=.9)
    ax.grid(alpha=.15)
    ax=axs[1,j]
    nfft=16*len(t)
    f=np.fft.rfftfreq(nfft,np.median(np.diff(t)))/1e3
    am=np.abs(np.fft.rfft(v-v.mean(),n=nfft))
    ax.plot(f,am/am[(f>=0)&(f<=16)].max(),color='#426578',lw=1)
    f0=float(r.loc[np.isclose(r.current_A,current),'repetition_kHz'].iloc[0])
    f_fft=float(r.loc[np.isclose(r.current_A,current),'fft_fundamental_kHz'].iloc[0])
    idx=int(np.argmin(abs(f-f_fft)))
    ax.scatter(f[idx],am[idx]/am[(f>=0)&(f<=16)].max(),color='#b94a14',s=14,zorder=4)
    for k in range(1,int(16/f0)+1):
        ax.axvline(f0*k,color='#c16b27',ls='--',lw=.8)
    ax.set(xlim=(0,16),ylim=(0,1.08),xlabel='Frequency (kHz)',ylabel='Normalized FFT magnitude',
           title=f'FFT: timing-derived $f={f0:.3f}$ kHz')
    ax.grid(alpha=.15)
fig.savefig(out/'Q_205_diagnostic.pdf');plt.close(fig)

# Replot Adi's original ODR results, without changing fits or uncertainties.
part=root/'part_a'
data=part/'data' if (part/'data').is_dir() else part
stats=pd.read_csv(part/'report_summary_4pct_unscaled.csv').set_index('Quantity')
def load(name):
    df=pd.read_csv(data/name)
    df=df.sort_values(df.columns[0])
    return df.iloc[:,0].to_numpy(float),df.iloc[:,2].to_numpy(float)
I,praw=load('diode_raw.csv')
IL,lraw=load('laser_current_raw.csv')
temp,traw=load('laser_temperature_raw.csv')
assert np.array_equal(I,IL)
kp=stats.loc['K_p','Value']; kl=stats.loc['K_L','Value']
def calibrated(raw,k):
    return raw*k/1000,np.hypot(.04*raw,.005/np.sqrt(3))*k/1000
P,sP=calibrated(praw,kp); L,sL=calibrated(lraw,kl); LT,sLT=calibrated(traw,kl)
sI=np.full_like(I,.005/np.sqrt(3)); sT=np.full_like(temp,.05/np.sqrt(3))
mask=I>=1.55
def cw_plot(x,y,sx,sy,mask,sl,intercept,xlabel,ylabel,title,filename):
    m=stats.loc[sl,'Value']; b=stats.loc[intercept,'Value']
    fig,(a,res)=plt.subplots(2,1,figsize=(3.6,2.85),sharex=True,layout='constrained',gridspec_kw={'height_ratios':[2.8,1.25]})
    a.errorbar(x[mask],y[mask],xerr=sx[mask],yerr=sy[mask],fmt='o',ms=3.5,color='#164c78',capsize=2,label='Fit data')
    if (~mask).any():
        a.errorbar(x[~mask],y[~mask],xerr=sx[~mask],yerr=sy[~mask],fmt='o',ms=3.5,mfc='white',mec='#777',ecolor='#777',capsize=2,label='Excluded')
    xx=np.linspace(-b/m,max(x)*1.02,160)
    a.plot(xx,m*xx+b,c='#b94a14',lw=1.3,label='ODR fit')
    a.set(ylabel=ylabel,title=title);a.legend(loc='upper left',fontsize=7,frameon=False)
    norm=(y[mask]-(m*x[mask]+b))/np.hypot(sy[mask],m*sx[mask])
    res.axhline(0,color='#555',ls='--',lw=.8)
    res.errorbar(x[mask],norm,yerr=1,fmt='o',ms=3.2,color='#164c78',capsize=2)
    res.set(xlabel=xlabel,ylabel='Norm. residual',ylim=(-2.6,2.6),yticks=[-2,0,2])
    for ax in (a,res): ax.grid(alpha=.15)
    fig.savefig(out/filename);plt.close(fig)
cw_plot(I,P,sI,sP,np.ones_like(I,dtype=bool),'Diode slope a_1','Diode intercept a_0','Diode current (A)','Pump power (W)','Diode response','adi_diode.pdf')
cw_plot(P,L,sP,sL,mask,'Slope efficiency alpha_S','Laser intercept b_L','Pump power (W)','Laser output power (W)','CW optical response','adi_cw_pump.pdf')
cw_plot(I,L,sI,sL,mask,'Direct P_L vs I slope m_LI','Direct P_L vs I intercept b_LI','Diode current (A)','Laser output power (W)','CW current response','adi_cw_current.pdf')
fig,ax=plt.subplots(figsize=(3.6,2.4),layout='constrained')
ax.plot(temp,LT,'--',lw=.8,c='#777')
ax.errorbar(temp,LT,xerr=sT,yerr=sLT,fmt='o',ms=4,capsize=2,color='#164c78')
ax.set(xlabel='Diode temperature (°C)',ylabel='Laser output power (W)',title='CW temperature response')
ax.grid(alpha=.15)
fig.savefig(out/'adi_temperature.pdf');plt.close(fig)
