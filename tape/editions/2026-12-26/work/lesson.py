import pickle,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=pickle.load(open('/tmp/w/p.pkl','rb'))['^GSPC']; C=[x[4] for x in S]; n=90; b=S[-n:]; off=len(S)-n
ma=lambda k:[sum(C[i-k+1:i+1])/k for i in range(off,len(S))]
f,a=plt.subplots(figsize=(11,6),dpi=110,facecolor="#0F0F10"); a.set_facecolor("#0F0F10")
for k,x in enumerate(b):
    col="#D4AF37" if x[4]>=x[1] else "#8C2F2B"; a.plot([k,k],[x[3],x[2]],color=col,lw=1.2); a.add_patch(plt.Rectangle((k-.32,min(x[1],x[4])),.64,max(abs(x[4]-x[1]),2),color=col))
a.plot(ma(200),color="#F4F1EA",lw=2,label="200-day average: 7,391"); a.plot(ma(50),color="#6FA8DC",lw=1.6,ls="--",label="50-day average: 7,406")
a.legend(facecolor="#0F0F10",edgecolor="#333",labelcolor="#F4F1EA",fontsize=12,loc="lower left"); st=13; a.set_xticks(range(0,n,st)); a.set_xticklabels([b[k][0].strftime("%m/%d") for k in range(0,n,st)],color="#bba76a",fontsize=11)
a.tick_params(axis="y",colors="#bba76a",labelsize=11); a.grid(alpha=.08); [s.set_visible(False) for s in a.spines.values()]
a.annotate("Dec 24\nclosed above both",(n-1,b[-1][2]),xytext=(-70,45),textcoords="offset points",color="#F3E6B8",fontsize=11,ha="center",arrowprops={"arrowstyle":"-","color":"#F3E6B8"})
a.set_title("S&P 500 index and its two famous averages",color="#D4AF37",fontsize=17,loc="left",pad=12); f.tight_layout(); f.savefig("charts/lesson.png",facecolor=f.get_facecolor())
