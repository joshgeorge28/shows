import re
def ed(p,R):
    s=open(p,encoding='utf-8').read()
    for a,b in R:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
ed('part2.py',[("In classic chart language that's a failed breakdown. In your old language, a liquidity sweep.","In chart language that's a failed breakdown. Some traders call it a liquidity sweep.")])
ed('part3.py',[
("In your old language, it swept the lows, and then it swept the highs.","It took out the stops below, and then it took out the stops above."),
("the same idea as the Aronson book you own.","the kind of testing David Aronson wrote a whole book about."),
("Micron had already nearly tripled this year","Micron had already tripled this year"),
("After a week when bank stocks were some of the heaviest weights in the market","After a Monday when bank stocks were some of the heaviest weights in the market"),
("For most of the last fifteen years, safe money paid close to nothing, so stocks were the only game in town.","For much of the last fifteen years, safe money paid very little, so stocks felt like the only game in town."),
("Cruise lines jumped after Carnival beat its profit estimate and said bookings for 2027 look strong.","Cruise lines jumped after Carnival said bookings for 2027 are running at record levels."),
("Carnival beat on profit and jumped 6.5% on Friday, with strong bookings for next year.","Carnival jumped 6.5% on Friday. Its profit forecast for 2027 was actually a little under what Wall Street wanted, but nearly two thirds of next year is already booked, at high prices. That's Micron in reverse. The number was soft and the stock flew, because the demand was better than people feared."),
("slipped to $638 billion, from $664 billion three months earlier.","slipped to $638 billion, from $664 billion three months earlier. Part of that was contracts it removed because of a new export rule."),
("What probably won't matter as much as people will say it does? The so-called Santa Claus rally. You'll hear about it all week. The end of December has been a friendly stretch over the years, but it's a small average, with plenty of misses, and it isn't a plan.\n",""),
('"""Apple','"""Apple') if False else ("That's a clean pattern, and it backs up our reading of the week.","That's a clean pattern, and it backs up our reading of the week."),
('mostly stayed out of the spending race, barely moved.','mostly stayed out of the spending race, barely moved.'),
('is not enough' if False else "Every one of those makes, moves or rents the machinery for AI.","Every one of those makes, moves or rents the machinery for AI."),
('""",None,[["AAPL","close",337.76]','""",[YF],[["AAPL","close",337.76]'),
('""",None,[["XLK","pct",7.82]','""",[YF],[["XLK","pct",7.82]'),
('""",None,[["VIX","high",25.57]','""",["https://finance.yahoo.com/quote/%5EVIX/history/"],[["VIX","high",25.57]'),
('and every one of them has a clear answer.""",None,','and every one of them has a clear answer.""",[TE],'),
])
s=open('part3.py',encoding='utf-8').read()
i=s.index('CH=[("open"'); s=s[:i]+'exec(open("part4.py",encoding="utf-8").read())\n'+s[i:]; open('part3.py','w',encoding='utf-8').write(s)
