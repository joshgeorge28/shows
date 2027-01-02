def ed(f,rs):
    t=open(f,encoding="utf-8").read()
    for a,b in rs:
        assert t.count(a)==1,(f,a[:60],t.count(a)); t=t.replace(a,b)
    open(f,"w",encoding="utf-8").write(t)
ed("part1.py",[('S("report","The jobs report: what it does to markets"','''S("report","The jobs report: where it came from","""A little history, because it explains why it's built this way.
The government started counting factory jobs during the First World War. Back then a job meant a factory job, more or less, so that's who they asked. The household survey came later, around 1940, at the end of the Great Depression. And there was a good reason for it. Nobody could agree on how many people were out of work. Some said 8 million, some said 15 million. They were trying to fix a problem they couldn't measure.
So they came up with the question we still use. Not, do you have a job? But, did you do any work for pay last week? And if you didn't, did you go out and look for some in the last four weeks?
That second part matters more than people think. If a man gives up and quits looking, he isn't counted as unemployed. He just drops out of the count. So the unemployment rate can get better while things are getting worse.
That's why the same report has a line called participation. It's the share of adults who are working or looking. It was 61.8% in November. If that number falls and unemployment falls with it, don't clap yet.""",["https://www.bls.gov/opub/hom/ces/data.htm",BLS],part="history")
S("report","The jobs report: what it does to markets"'''),
('S("report","The jobs report: what it means for a store"','''S("report","The jobs report: three practice runs","""Let's practice, so Friday isn't the first time you do it. I'll make up three reports, and you call them before I do.
Report one. 140,000 jobs. Pay up 0.4% for the month. The last two months revised up. What is it? Hot, all the way through. I'd expect yields and the dollar to rise, and stocks to have a hard morning, because it makes another hike more likely.
Report two. 140,000 jobs again. But pay is up only 0.2%, and the last two months are cut by 90,000. Same headline. Completely different report. Add the cut to the gain, and you've got 50,000 new jobs. If the market jumps on the headline, that jump could fade.
Report three. Minus 30,000 jobs, and unemployment goes up to 4.3%. Weak. The first reaction might be a rally in bonds, and maybe in stocks, because the Fed could stop. Then somebody asks the next question. If people are losing jobs, who's going to buy the stuff? Two weak reports in a row would be the first time that question gets serious.
See how you need at least three numbers to call it? Anybody who gives you a verdict off one number hasn't read it.
And a word for the trader in you. Spreads get wide and prices jump in those first seconds. Nobody says you have to be in there. Watching one jobs report closely, with a pencil, will teach you more than trading five of them.""",[BLS,CNBCF],part="read")
S("report","The jobs report: what it means for a store"''')])
ed("part2.py",[("They'd been over 50,000 since the middle of the month, and they lost it on Thursday.","They'd closed over 50,000 every day since December 18, and they lost it on Thursday."),
("and that was the best price since early in the fall slide. It never saw that price again. Every day this week had a lower high than the day before, and a lower low, too, after Monday.","and that was the best price of December. It never saw that price again. Every day this week had a lower high than the day before."),
("And that's all it was for about thirty years. Six ordinary","And that's all it still was more than twenty years later. Six ordinary"),
('S("futures","The Dow and the Russell"','''P("futures","V5tNQFPoXi8","3:16","5:04","tastylive: the chart damage in the S&P and the Nasdaq","let's take a look at the price action itself here","selling pressure is once again gaining momentum.")
S("futures","The Dow and the Russell"'''),
("Dow futures closed at 49,806.","Same two levels you just heard from me, from somebody who got there by himself. When two people draw the same line without talking, it's usually because the line's really there.\nDow futures closed at 49,806."),
("So what the companies say about 2027 will matter more than what they made in 2026.","So what the companies say about 2027 will matter more than what they made in 2026.\\nAnd not everybody believes the 16%. Here's that argument."),
('S("earnings","How to read one in three questions","""Since','''P("earnings","f-ZatcE-y6E","27:33","28:47","The Compound: 16% profit growth, or 5%?","consensus is calling for about 16% earnings growth","How are we doing those bottoms up numbers?")
S("earnings","Why two smart groups disagree","""That's a real split, and it's worth understanding. The people who follow one company at a time talk to that company. Companies are always hopeful. So when you add up all those hopeful forecasts, you get a hopeful total. The people who start with the whole economy look down at the same year and ask what could go wrong for everybody at once.
Usually the truth lands in between, and estimates get trimmed as the year goes on. That's normal. What matters is how fast they get trimmed.
Here's a fund manager who thinks the best of the AI profit growth is already behind us. He still likes the companies. He just doesn't think the easy part lasts.""",["https://www.youtube.com/watch?v=f-ZatcE-y6E"])
P("earnings","a7i3iyqKyMc","0:36","2:21","Schwab Network: have AI profit margins peaked?","I think if you just look how the market's trading","It's going to put stress on their balance sheets cash flows.")
S("earnings","How to read one in three questions","""That ties two of today's stories together. AI companies are borrowing more, and the price of borrowing just went up. Keep that one.
Since'''),
('S("company","Ross Stores: one idea to take to work"','''S("company","Ross Stores: how to check one yourself","""You don't need a Wall Street terminal to study this company. You need twenty minutes and a pair of shoes. Here's what somebody who analyzes stores for a living looks at.
First, the racks. Are they full and tidy at four o'clock on a Saturday? If they're a mess, there aren't enough people working, or nobody's directing them. In a store like this, a messy rack is money on the floor. Nobody buys what they can't find.
Second, the brands. Do you see names you know? When the buyers are doing well, you'll see a few things that make you say, how'd they get that? When it's all brands you've never heard of, the good deals aren't coming in.
Third, the markdown stickers. A few are healthy. It means they're clearing out old goods. A whole wall of them means somebody bought wrong.
Fourth, the line. How many people are waiting, and how many registers are open? A person holding $40 worth of clothes who gives up and leaves is the most expensive person in the building.
And last, the door. Every store loses goods to theft and mistakes. The trade word is shrink. Look at how they handle it. Are they greeting people? A friendly hello at the door is the cheapest security there is.
Do that at a Ross, and then at the TJ Maxx across the road. You'll learn more about retail in one afternoon than in a week of reading.""",[TK],part="risks")
S("company","Ross Stores: one idea to take to work"''')])
ed("part3.py",[("Look at what real estate and utilities were doing down near the bottom with tech.","Look at real estate and utilities, in the bottom half with tech."),
('["XLU","pct",-2.45]],board="sectors")','["XLU","pct",-2.45]],board="sectors",src=["https://finance.yahoo.com/markets/"])'),
("Under that there isn't much until the December 16 low, at 6,922.25. That's a long way down, and it's why 7,218.50 matters.","Under that, the December 16 low is at 6,922.25. That's a long way down, and it's why 7,218.50 matters."),
("The worst day of 2026 was November 5. Two of the best came within weeks of it. They're neighbors. The big up days happen in the middle of the mess, when it feels the worst.","The second worst day of 2026 was Friday, November 20. The best day was the very next one, Monday, November 23. They're neighbors. The big up days happen in the middle of the mess, when it feels the worst.")])
