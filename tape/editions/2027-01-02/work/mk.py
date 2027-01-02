import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); ns={}
for f in("part1.py","part2.py","part3.py"): exec(open(f,encoding="utf-8").read(),ns)
calls=[
{"key":"sp_week","kind":"direction","market":"S&P futures","pick":"Down for the week","chance":52,"rule":{"type":"dir","sym":"ES","pick":"down"},"say":"One. S&P futures finish next week lower than 7,315.50. I'm 52% sure, so it's barely more than a coin flip."},
{"key":"sp_path","kind":"path","market":"S&P futures","pick":"7,218.50 before 7,393.50","chance":40,"rule":{"type":"first","sym":"ES","up":7393.5,"down":7218.5,"pick":"down"},"say":"Two. S&P futures close below 7,218.50 before they close above 7,393.50. I give that 40%. There's a good chance that neither one happens."},
{"key":"gold_week","kind":"direction","market":"Gold","pick":"Up for the week","chance":53,"rule":{"type":"dir","sym":"GC","pick":"up"},"say":"Three. Gold finishes the week higher than $3,596.70. 53%. It rose through a strong dollar on Thursday, and that's the whole reason."},
{"key":"rates_week","kind":"direction","market":"10-year yield","pick":"Up for the week","chance":54,"rule":{"type":"dir","sym":"US10Y","pick":"up"},"say":"Four. The 10-year yield finishes the week above 5.2%. 54%."},
{"key":"event","kind":"event","market":"Jobs report (Fri Jan 8)","pick":"Payrolls between 0 and 130,000","chance":60,"rule":{"type":"event","how":"Right if the first-print December nonfarm payrolls change released Jan 8 2027 by BLS is from 0 to +130,000 inclusive. Anything else is wrong. Not released that day = void."},"say":"Five. Friday's first jobs number lands between zero and 130,000. 60%."},
{"key":"chips","kind":"leader","market":"Chips vs S&P","pick":"S&P fund beats the chip fund","chance":52,"rule":{"type":"beats","a":"SPY","b":"SMH"},"say":"Six. The S&P fund does better than the chip fund again. 52%."}]
for i in ns["I"]:
    if "CALL_TEXT" in i.get("text",""): i["text"]=i["text"].replace("CALL_TEXT","\n".join(c["say"] for c in calls))
CH=[("open","The week in one minute"),("board","Scoreboard"),("why","What moved it and why"),("data","The reports"),("report","Report of the week: the jobs report"),("dollar","The dollar"),("futures","Your futures"),("stocks","Big movers"),("earnings","Earnings"),("company","Company deep dive: Ross Stores"),("under","Under the hood"),("levels","Key levels"),("lesson","Chart lesson"),("long","Long-term corner"),("ahead","The week ahead"),("close","Three things")]
P={"date":"2027-01-02","title":"Week of Dec 28\u201331","chapters":[{"id":a,"title":b} for a,b in CH],"items":ns["I"],"calls":calls,
"company":{"name":"Ross Stores","symbol":"ROST","why_now":"A plain, touchable business after Nvidia; down about 24% from its August high while sales grow","videos":[],"no_clip_reason":"No company video with a readable transcript arrived in time"},
"report":{"name":"The jobs report","why_now":"The December report lands Friday January 8 at 8:30 AM","videos":[],"no_clip_reason":"No explainer with a readable transcript was found this week"},
"takeaways":["It was a rate scare: stocks and bonds fell together, the dollar rose all four days, and the 10-year ended the year at 5.2%. Oil and weak auctions did most of the pushing.","A floor broke and a ceiling held: S&P futures closed under 7,344 and three times now have been turned away near 7,500.","Friday's jobs number is a first draft. Read the revisions and the pay before you believe the headline."]}
json.dump(P,open("../plan.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("words",sum(len(x["text"].split()) for x in ns["I"] if "text" in x),"long",[(x["say"],len(x["text"].split())) for x in ns["I"] if "text" in x and len(x["text"].split())>255])
