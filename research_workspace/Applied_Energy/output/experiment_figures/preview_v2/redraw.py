"""Redraw manuscript figures 5–10 from the archived study inputs."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import dates as mdates
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MaxNLocator

OUT = Path(__file__).resolve().parent
QA = OUT.parents[2] / "tmp/experiment_figure_checks/v2"
QA.mkdir(parents=True, exist_ok=True)
PAPER = Path("D:/PyCharmPojects/Agno_prediction/FOR_PAPER")
sys.path.insert(0, str(PAPER))
import plot_descriptive_load_patterns as descriptive
import plot_forecasting_performance_paper_ready as performance
import plot_three_sector_analysis as analysis
sys.path.insert(0, str(Path.home()/".codex/skills/nature-figure/scripts"))
from audit_panel_alignment import require_matplotlib_panel_alignment

sectors = {"y_resident":"Residential", "y_agri":"Agricultural", "y_proxy_industry":"Proxy commercial & industrial"}
palette = ["#285c87", "#24746a", "#95553e"]
ink, grey, blue = "#243544", "#81909a", "#226c94"
mpl.rcParams.update({"font.family":"Times New Roman", "font.size":8, "axes.titlesize":9,
    "axes.titleweight":"bold", "axes.labelcolor":ink, "text.color":ink, "axes.edgecolor":"#87959e",
    "axes.spines.top":False,"axes.spines.right":False,"axes.linewidth":0.55,
    "xtick.color":ink,"ytick.color":ink,"xtick.major.size":2.4,"ytick.major.size":2.4,
    "xtick.labelsize":7.5,"ytick.labelsize":7.5, "legend.frameon":False, "svg.fonttype":"none","ps.fonttype":42,"pdf.fonttype":42,
    "axes.axisbelow":True,"savefig.facecolor":"white"})
daily = descriptive.load_data().set_index("date")
fits = {}
for run in performance.RUNS:
    fit, _, metrics = performance.load_run(run)
    valid = fit.loc[performance.eval_mask(fit)].set_index("date").sort_index()
    assert valid.index.is_unique
    fits[run["key"]] = valid
common = fits["y_agri"].index.intersection(fits["y_resident"].index).intersection(fits["y_proxy_industry"].index).sort_values()[-120:]
assert len(common)==120
print("Common window:",common.min(),common.max())

def stack(n=3, height=3.7, top=.91, sharex=True):
    fig, axes = plt.subplots(n,1,sharex=sharex,figsize=(3.52,height))
    fig.subplots_adjust(left=.16,right=.98,bottom=.09,top=top,hspace=.60)
    for ax in axes:
        ax.grid(axis="y",color="#e2e7e9", linewidth=.45)
        ax.yaxis.set_major_locator(MaxNLocator(3))
        ax.margins(x=.005)
    return fig,axes

def title(ax, index, name):
    accent = palette[index] if name in sectors.values() else ink
    ax.set_title(f"({chr(97+index)})  {name}",loc="left",pad=4,color=accent)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y",length=0)
    ax.spines["bottom"].set_color("#b0bec3")

def save(fig,name):
    if len(fig.axes)>1:
        if name != "fig09_weather_correlations":  # The heatmap has one data panel plus a color scale.
            require_matplotlib_panel_alignment(fig,json_out=QA/(name+".alignment.json"))
    fig.savefig(OUT/(name+".pdf"))
    fig.savefig(OUT/(name+".png"),dpi=320)
    fig.savefig(QA/(name+".svg"))
    plt.close(fig)

def legend(fig,ax):
    fig.legend(*ax.get_legend_handles_labels(),loc="upper center",bbox_to_anchor=(.54,1.015),
               ncol=3,handlelength=1.8,columnspacing=1.1,fontsize=7.5)

fig,axes=stack(height=4.02,sharex=False)
fig.subplots_adjust(hspace=.83)
for i,((key,name),ax,col) in enumerate(zip(sectors.items(),axes,palette)):
    series=daily[key].loc[daily[key].first_valid_index():daily[key].last_valid_index()]
    ax.plot(series,color="#a9bbc3",lw=.54,label="Daily purchases")
    ax.plot(series.rolling(30,min_periods=7).mean(),color=ink,lw=1.22,label="30-day mean")
    ax.set_xlim(series.index[0],series.index[-1])
    if key=="y_proxy_industry":
        ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1,7]))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    else:
        ax.xaxis.set_major_locator(mdates.YearLocator(2))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    title(ax,i,name)
legend(fig,axes[0])
save(fig,"fig05_daily_trends")

fig,axes=stack(2,3.12,.87)
for i,(key,name) in enumerate(sectors.items()):
    stats=daily[key].dropna().groupby(lambda t:t.year).agg(["mean","std"])
    for ax,values in zip(axes,[stats["mean"],stats["std"]/stats["mean"]]):
        ax.plot(stats.index,values,marker=["o","s","^"][i],ms=4.0,mec=palette[i],mew=.85,mfc="white",color=palette[i],lw=1.2,label=["Residential","Agricultural","Proxy C&I"][i])
title(axes[0],0,"Mean daily purchases")
title(axes[1],1,"Within-year coefficient of variation")
axes[0].set_ylim(bottom=0)
axes[1].set_ylim(bottom=0)
axes[1].set_xlim(2017.73,2025.29)
axes[-1].set_xticks(range(2018,2026),["2018","2019","2020","2021","2022","2023","2024","2025"])
legend(fig,axes[0])
save(fig,"fig06_annual_profiles")

fig,axes=stack(top=.94)
for i,((key,name),ax,col) in enumerate(zip(sectors.items(),axes,palette)):
    vals=[s.dropna().to_numpy() for _,s in daily[key].groupby(daily.index.month)]
    for month,values in enumerate(vals,1):
        descriptive.draw_half_violin(ax,month,values,col,width=.43,alpha=.34)
        low,q1,median,q3,high=np.quantile(values,[.10,.25,.5,.75,.90])
        x=month+.14
        ax.vlines(x,low,high,color=col,lw=.65)
        ax.add_patch(plt.Rectangle((x-.09,q1),.18,q3-q1,fc=col,ec=col,lw=.5))
        ax.hlines(median,x-.09,x+.09,color="white",lw=.8)
    title(ax,i,name)
axes[-1].set(xlim=(.43,12.55),xticks=range(1,13),xticklabels="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())
fig.supylabel("Daily purchases",x=.004,fontsize=8)
save(fig,"fig07_monthly_distributions")

def prediction(ax,df):
    ax.fill_between(df.index,df.y_true,df.y_fit_1step,color="#dae8ed",alpha=.9,lw=0)
    ax.plot(df.index,df.y_true,color="#274b64",lw=.94,label="Observed")
    ax.plot(df.index,df.y_fit_1step,color="#b25435",lw=1.12,ls=(0,(3.4,1.30)),label="One-step forecast")

fig,axes=stack()
for i,((key,name),ax) in enumerate(zip(sectors.items(),axes)):
    prediction(ax,fits[key].tail(365))
    title(ax,i,name)
axes[-1].xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1,4,7,10]))
axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
fig.supylabel("Daily purchases",x=.004,fontsize=8)
legend(fig,axes[0])
save(fig,"fig08_one_step")

# Use the same archived coefficients as the manuscript. Group rows by weather quantity.
corr=pd.read_csv(analysis.CORR_PATH,index_col=0).loc[list(sectors)]
labels={"temp_mean":"Mean temperature","temp_max":"Maximum temperature","temp_min":"Minimum temperature",
    "feels_mean":"Apparent temperature","rh_mean":"Relative humidity","pres_mean":"Pressure",
    "wind_mean":"Wind speed","precip_sum":"Precipitation","evap_sum":"Evaporation",
    "cloud_mean":"Cloud cover","sun_sum":"Sunshine duration","rad_sum":"Solar radiation"}
fig,ax=plt.subplots(figsize=(3.52,3.30))
fig.subplots_adjust(left=.40,right=.985,bottom=.17,top=.87)
array=corr[list(labels)].T.to_numpy()
cmap=LinearSegmentedColormap.from_list("correlation",["#23567e","#e7eff3","#fcfaf5","#f3d2b9","#ac512e"])
mesh=ax.pcolormesh(array,cmap=cmap,vmin=-.7,vmax=.7,edgecolors="white",linewidth=1)
for r,row in enumerate(array):
    for c,val in enumerate(row):
        ax.text(c+.5,r+.5,f"{val:+.3f}".replace("-","−"),ha="center",va="center",color="white" if val<-.52 else ink,fontsize=8)
ax.set(xlim=(0,3),ylim=(len(labels),0),xticks=np.arange(3)+.5,yticks=np.arange(len(labels))+.5)
ax.set_xticklabels(["Residential","Agricultural","Proxy C&I"],fontsize=7.5)
ax.set_yticklabels(labels.values())
ax.xaxis.tick_top()
ax.tick_params(length=0,pad=3)
for spine in ax.spines.values(): spine.set_visible(False)
fig.text(.018,.966,"Weather variable",weight="bold")
fig.text(.695,.966,"Pearson correlation",ha="center",weight="bold")
scale=fig.colorbar(mesh,cax=fig.add_axes([.43,.077,.51,.026]),orientation="horizontal",ticks=[-.7,0,.7])
scale.outline.set_visible(False)
scale.ax.tick_params(length=0,labelsize=7)
save(fig,"fig09_weather_correlations")

fig,grid=plt.subplots(3,2,figsize=(7.16,3.93),sharex=True)
fig.subplots_adjust(left=.08,right=.98,bottom=.11,top=.84,hspace=.62,wspace=.22)
for i,(key,name) in enumerate(sectors.items()):
    left,right=grid[i]
    df=fits[key].loc[common]
    prediction(left,df)
    error=df.y_fit_1step-df.y_true
    right.bar(common,error,width=.95,color=np.where(error>=0,"#b86641","#477e9d"),linewidth=0)
    limit=1.08*error.abs().max()
    right.set_ylim(-limit,limit)
    right.spines["left"].set_visible(False)
    right.tick_params(axis="y",length=0)
    right.axhline(0,color=grey,lw=.55)
    title(left,i,name)
    for ax in (left,right):
        ax.grid(axis="y",color="#e2e7e9",lw=.45)
        ax.yaxis.set_major_locator(MaxNLocator(3))
        ax.xaxis.set_major_locator(mdates.MonthLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
        ax.margins(x=.005)
fig.text(.055,.96,"Daily purchases",weight="bold",fontsize=10)
fig.text(.554,.96,"Forecast minus observed",weight="bold",fontsize=10)
fig.legend(*grid[0,0].get_legend_handles_labels(),loc="upper left",bbox_to_anchor=(.047,.953),ncol=2,fontsize=7.5)
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color="#b86641",label="Overprediction"),Patch(color="#477e9d",label="Underprediction")],
           loc="upper left",bbox_to_anchor=(.544,.953),ncol=2,fontsize=7.5,handlelength=1.1)
for ax in grid[-1]: ax.set_xlabel("2025")
save(fig,"fig10_forecast_errors")

