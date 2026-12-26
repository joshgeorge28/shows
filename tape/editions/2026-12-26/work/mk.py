import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); ns={}
exec(open("part1.py",encoding="utf-8").read(),ns); exec(open("part2.py",encoding="utf-8").read(),ns)
def comp():
    if os.path.exists("company_clip.json"): ns["I"].append(json.load(open("company_clip.json",encoding="utf-8"))["item"])
    else: ns["P"]("company","V5-OWC6dvRw","1:06","2:43","A guest on Schwab Network: what Nvidia is without its founder","One of those strong companies, based on the numbers, is Nvidia.","But I do think this company has a strong foundation no matter where that went at.")
ns["CLIP_COMPANY"]=comp; exec(open("part3.py",encoding="utf-8").read(),ns)
CH=[("open","The week in one minute"),("board","Scoreboard"),("why","What moved it and why"),("data","The reports"),("report","Report of the week: PCE"),("dollar","The dollar"),("futures","Your futures"),("stocks","Big movers"),("earnings","Earnings"),("company","Company deep dive: Nvidia"),("under","Under the hood"),("levels","Key levels"),("lesson","Chart lesson"),("long","Long-term corner"),("ahead","The week ahead"),("close","Three things")]
P={"date":"2026-12-26","title":"Week of Dec 21\u201324","chapters":[{"id":a,"title":b} for a,b in CH],"items":ns["I"],
"company":{"name":"NVIDIA","symbol":"NVDA","why_now":"Credit rating cut and a China chip bill in the same week; the stock at the center of the fall","videos":json.load(open("company_clip.json",encoding="utf-8"))["videos"] if os.path.exists("company_clip.json") else []},
"report":{"name":"PCE inflation","why_now":"Released Wed Dec 23; core at a three-year high","videos":[]},
"takeaways":["The S&P 500 rose 1.78% without its favorite stocks: chips fell nearly 5% and the money moved to other groups instead of leaving.","The Fed's inflation gauge (core PCE) is at 3.4%, a three-year high, and the 10-year yield closed above 5% all four days. Stocks ignored both.","The VIX is under 15 while big speculators more than doubled their bets against the S&P. Both can't be right."]}
json.dump(P,open("../plan.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
