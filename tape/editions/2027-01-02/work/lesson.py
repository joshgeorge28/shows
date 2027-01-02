import json,datetime as dt,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=json.load(open("/tmp/wt.json"))["S"]; C=[x[4] for x in S]; n=170; b=S[-n:]; off=len(S)-n
ma=lambda k:[sum(C[i-k+1:i+1])/k for i in range(off,len(S))]
f,a=plt.subplots(figsize=(11,6),dpi=110,facecolor="#0F0F10"); a.set_facecolor("#0F0F10")
a.plot([x[4] for x in b],color="#D4AF37",lw=1.5,label="S&P 500"); m2,m5=ma(200),ma(50)
a.plot(m2,color="#F4F1EA",lw=2.2,label="200-day average: 7,405"); a.plot(m5,color="#6FA8DC",lw=2,ls="--",label="50-day average: 7,378")
a.legend(facecolor="#0F0F10",edgecolor="#333",labelcolor="#F4F1EA",fontsize=13,loc="lower left"); st=24; a.set_xticks(range(0,n,st)); a.set_xticklabels([dt.date.fromisoformat(b[k][0]).strftime("%b %d") for k in range(0,n,st)],color="#bba76a",fontsize=12)
a.tick_params(axis="y",colors="#bba76a",labelsize=12); a.grid(alpha=.08); [s.set_visible(False) for s in a.spines.values()]
k=[x[0] for x in b].index("2026-12-29"); a.annotate("Dec 29\nblue drops under white",(k,m5[k]),xytext=(-250,-150),textcoords="offset points",color="#F3E6B8",fontsize=13,ha="center",arrowprops={"arrowstyle":"->","color":"#F3E6B8"})
a.set_title("The \"death cross\" on the S&P 500",color="#D4AF37",fontsize=18,loc="left",pad=12); f.tight_layout(); f.savefig("../charts/lesson.png",facecolor=f.get_facecolor())
