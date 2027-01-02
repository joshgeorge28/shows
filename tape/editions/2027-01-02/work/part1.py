SIX31="https://www.stocktitan.net/articles/stock-market-today-live-december-31-2026"
D30="https://www.stocktitan.net/articles/stock-market-today-live-december-30-2026"
D29="https://www.stocktitan.net/articles/stock-market-today-live-december-29-2026"
D28="https://www.stocktitan.net/articles/stock-market-today-live-december-28-2026"
FACT="https://thefactum.ai/articles/61b06333-8015-4a06-a17b-613c57aff19a"
CNBCF="https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html"
MINB="https://stockcircle.com/feed/fed-minutes-almost-every-official-expects-more-rate-hikes-and-a-couple-wanted-a-ca501f28"
OILN="https://www.euronews.com/2026/12/31/oil-prices-jump-more-than-4-as-crude-heads-for-biggest-annual-gain-in-five-years"
OILS="https://www.riotimesonline.com/oil-markets-latam-thursday-december-31-2026/"
CU="https://finance.yahoo.com/economy/policy/articles/trump-signs-proclamation-imposing-15-025544416.html"
CUAP="https://www.usnews.com/news/us/articles/2026-12-31/trump-hits-copper-with-a-15-tariff-potentially-adding-to-inflationary-pressure-in-housing-and-tech"
LAW="https://www.tradelawcounsel.com/insights-news/2026/12/30/export-controls-modernization-act-to-become-law-without-presidential-signature"
RARE="https://dailyletter.us/story/congress-writes-chip-curbs-law-china-rare-earth-controls-return-nine-days"
CAL="https://finviz.com/calendar/economic?dateFrom=2026-12-28"
SCHW="https://www.schwab.com/learn/story/weekly-traders-outlook"
TRADE="https://daveweisberger.substack.com/p/the-fed-up-report-closing-recap-tuesday-c84"
BLS="https://www.bls.gov/news.release/empsit.nr0.htm"
YF="https://finance.yahoo.com/markets/"
GSPC="https://finance.yahoo.com/quote/%5EGSPC/history/"
I=[]
def S(ch,say,text,src=None,facts=None,**k):
    d={"say":say,"ch":ch,"text":text}
    if src: d["src"]=src
    if facts: d["facts"]=facts
    d.update(k); I.append(d)
def C(ch,vid,dur,head): I.append({"clip":vid,"ch":ch,"start":0,"end":dur,"headline":head,"whole":True})
def P(ch,vid,a,b,head,cue,cue_end): I.append({"clip":vid,"ch":ch,"start":a,"end":b,"headline":head,"cue":cue,"cue_end":cue_end})

S("open","The week in one minute","""Good morning, Josh, and happy New Year. This is The Weekly Tape for the week of December 28 through December 31, 2026. Four trading days, and stocks lost ground on every one of them.
Here it is in three sentences. The Fed told us that almost everybody in the room expects to keep raising rates. Then, late Wednesday, reports said the president was weighing new strikes on Iran, and oil jumped almost 6% on Thursday. And the 10-year Treasury yield shot up to 5.2%, the highest finish to any year since 1999.
The S&P 500 fell 2.22%. It still ended 2026 up 6.1%, and it's about 7% under its October record.
Last week I asked you whether that rally was strength or an empty room. This week gave us an answer. So here's the question for today. Did something really change, or did the market just stop ignoring what was already there?""",[SIX31,FACT,CNBCF],[["SPX","pct",-2.22],["CL","pct",-.07]])
S("open","How the show runs","""The plan is the same as last week. Scoreboard, then what really moved prices, then the economic reports. Our report lesson this week is the big one, the monthly jobs report, because the next one lands this Friday morning. I want you to know how to read it before it hits.
Then the dollar, your futures, the big stock moves, and a quiet corner called earnings. Our company this week is Ross Stores. After Nvidia, I wanted a business you can walk into and touch, and there's a lot in it for anybody who wants to run a store well. Then we go under the hood, key levels, a chart lesson on something called a death cross, the long-term corner, and the week ahead.
And there's something new at the end. Starting today, this show makes real calls about the next week, says how sure it is, and gets graded in public the following Saturday. You asked for that, and you were right to ask.
This is education, not financial advice. Nobody here will tell you to buy or sell anything.""")
S("open","Catching you up","""Here's what changed since last Saturday.
When we left off, the S&P had climbed for a week and a half, the fear gauge was under 15, and the market was shrugging at a 5% interest rate. Three things were hanging over it. A chip bill. The war with Iran. And a Fed that wasn't done.
All three came back this week. The chip bill is now law. The president wouldn't sign it, and he wouldn't veto it, so it became law by itself on New Year's Day. The Iran war, which had gone quieter, is back on the front page. And the Fed's own notes said out loud what the bond market was already worried about.
There was one new thing nobody had on their list. Early Monday the United States struck a military site at the port of Havana, in Cuba. Stocks dipped overnight, and by the close they'd taken most of it back.
If you follow one market into Monday, make it crude oil this time. The futures open Sunday evening, and they'll have a whole weekend of Iran news to deal with. Look once Sunday night and once Monday at the close.""",[LAW,D28,SIX31],[["VIX","close",17.69]])

S("board","The scoreboard: stocks","""The scoreboard. These are the March futures, from the Christmas Eve close to the New Year's Eve close.
S&P 500 futures finished at 7,315.50, down 2.39%. Nasdaq futures closed at 27,493.25, down 2.76%. Dow futures closed at 49,806, down 2.11%. And the Russell 2000, the small companies, had the worst week of the four. It closed at 2,636, down 3.07%.
Last week the Dow led and the Nasdaq lagged, and you could tell a story about money moving from one group to another. You can't tell that story this week. Everything went down, and it went down by about the same amount.
That's a useful thing to notice. When one group falls, it's usually about that group. When everything falls together, it's usually about something they all share. And the thing that every stock shares is the price of money.
Small companies falling the most fits that. They borrow more, and more of their loans reset when rates move.""",None,[["ES","close",7315.5],["ES","pct",-2.39],["NQ","close",27493.25],["NQ","pct",-2.76],["YM","close",49806],["YM","pct",-2.11],["RTY","close",2636],["RTY","pct",-3.07]],board="markets")
S("board","The scoreboard: everything else","""Everything else. Gold closed at $3,596.70, down 1.37% for the week, but up 1.79% on Thursday alone. Silver closed at $42.74, flat on the week after jumping more than 5% on Thursday. Crude oil finished at $80.87. That's down seven hundredths of one percent, and it hides the wildest ride on the board. We'll get there.
The dollar index rose to 107.44, up 1.3%, its fourth gain in four days. The 10-year Treasury yield went from 5.03% to 5.20%. That's about 17 basis points, and a basis point is one hundredth of a percent. In the bond world, that's a big week.
The VIX, the fear gauge, closed at 17.69, up 19%. Higher, but nowhere near panic.
And Bitcoin, one line. It's around $47,000 this morning, and it lost 44% in 2026.
So put it together. Stocks down, bonds down, gold down, dollar up. When stocks and bonds fall on the same days, there's no place to hide except cash. That's what a rate scare looks like.""",[YF],[["GC","close",3596.7],["GC","pct",-1.37],["SI","close",42.736],["CL","close",80.87],["CL","pct",-.07],["DXY","close",107.44],["DXY","pct",1.3],["US10Y","bps",17.2],["US10Y","close",5.2],["VIX","close",17.69],["VIX","pct",19.37]])
S("board","Day by day","""Walk through it with me, in S&P futures.
Monday, down 0.19%. The Cuba strike hit overnight, and futures sank. Then buyers showed up, and it closed almost flat.
Tuesday, down 0.34%. Nothing dramatic. Memory chips got hit, Google admitted that a hacker had copied some of its AI code, and a Treasury auction went badly.
Wednesday, down 0.85%. The Fed's minutes came out at two o'clock, and the low of the day came about forty minutes later.
Thursday, down 1.03%. Oil was already flying before breakfast, yields climbed all morning, and there was a brand new tariff on copper. At one point the S&P was off about 1.5% for the day.
Look at the pattern in those four numbers. 0.19, 0.34, 0.85, 1.03. Every day was worse than the one before. And the distance from high to low went from about 50 points on Tuesday to more than 120 on Thursday. A market that's calming down gets quieter. This one got louder each day, right into the holiday.""",[SIX31,D30,D29,D28],[["ES","pct",-2.39]])

S("why","The big question","""So what moved it? I count four things. The Fed's minutes. Oil and Iran. The bond market itself, which had a bad week before either of those. And the chip stocks, which had their own troubles.
I'll take them one at a time, with the same test as always. Did the timing fit? Did the right things move? And what would prove it wrong?
I'll start with the bond market, because that's where the trouble started, and most headlines began the story two days too late.""",[SIX31])
S("why","One: nobody showed up to lend","""Every week the government borrows money by selling notes. Think of an auction. If plenty of bidders show up, the government gets a good rate. If they don't, it has to pay more.
On Monday it sold $69 billion of 2-year notes and $70 billion of 5-year notes, and both went for higher yields than traders expected. Then on Tuesday it sold $44 billion of 7-year notes. For every dollar for sale, there were $2.30 of bids. That sounds like plenty. It was the weakest showing for a 7-year sale since December of 2021.
So three sales in a row came up short. You could blame the calendar. A lot of big buyers are on vacation that week. That's a fair point, and it's why I'd call this good evidence and not proof. The test comes this month, when the next round of sales happens with everybody back at their desks. If those go fine, this was a holiday. If they don't, lenders are asking for a raise, and that matters for every mortgage and every stock in the country.
Here's the floor report from Tuesday afternoon.""",[D29])
C("why","jP71zm4bvB8",179,"CME Group: 10-year notes fall to a three-and-a-half-week low after weak auctions")
S("why","Two: the Fed says it out loud","""Second driver. Wednesday at 2:00 PM, the Fed released the notes from its December meeting.
Here's what they said, in plain words. Almost all of the officials think more rate hikes will probably be needed. Most of them said progress on inflation had stalled. A couple of them had seen a case for raising rates by half a point in December, twice the normal size. And they pointed at a few causes. Energy, tariffs, and the building boom in AI data centers.
Stop on that last one. For three years, AI has been the reason to own stocks. Now the Fed is saying that the same boom is helping to keep inflation alive, and that's a reason to raise rates, and that hurts stocks. The market's favorite story just turned around and bit it.
Now the timing. The S&P fund was already down about 1% one minute before the release. It hit its low about forty minutes after, and then it climbed back some. So the minutes pushed on a market that was already falling. They didn't start it.""",[CNBCF,MINB,D30])
C("why","irnS2fNq9nI",107,"CME Group: Nasdaq futures fall a third day as the Fed points at data centers")
S("why","Grading the Fed evidence","""One small fix to that. He said the Nasdaq low was 26,631. It was 27,631. Easy slip.
Now let me be careful with the Fed, because the headlines gave it too much credit. If those minutes had really shocked people, the 10-year yield should have jumped on Wednesday. It didn't. It closed at 5.06%, just about where it was on Tuesday. And the odds of a January rate hike, the way traders price it, were 85% before the minutes and still about 85% after.
So the minutes confirmed what bond traders believed already. They gave stock traders one more reason to sell. I'd call that a real cause, and a medium one.
What would prove me wrong? If yields had started climbing at two o'clock on Wednesday and never looked back. They waited until Thursday. Something else did that.""",[D30])
S("why","Three: oil and Iran","""Here's the something else.
Through Wednesday, oil was falling. It went from $80.93 to $76.36 in three days. The government's count showed five million more barrels in storage than the week before. If the week had ended there, we'd be talking about cheaper gas.
Then, Wednesday night, the president met with his national security team. The New York Times and Axios reported that he was weighing another round of strikes on Iran, maybe within days. Iran's army said that seven ships had hit mines near the Strait of Hormuz. A maritime center that tracks those waters said the mine claims weren't confirmed, and that ships had been hit by projectiles. About a fifth of the world's oil has normally gone through that water, so nobody waits around for the details.
Crude jumped 5.91% on Thursday, back to $80.87. It gave back three days of losses in one morning.
And now look at the 10-year yield on the clock. 5.13% at seven in the morning. 5.16% at ten. 5.19% by eleven. It rose along with oil, hour by hour. That's why I'd call this the strongest evidence of the week. Oil up means prices up, prices up means the Fed keeps going, and the bond market did that math before lunch.""",[SIX31,OILN,OILS,D30],[["CL","close",80.87]])
P("why","V5tNQFPoXi8","5:24","7:25","tastylive: crude surges, and why this kind of move can fade","And of course, um, as we were just alluding, this is the issue.","But this need not be a story with long legs if let's say a strike doesn't occur.")
S("why","What the bond pit said Thursday","""I like the last thing he said there. A move made on a rumor can unmake itself just as fast. We'll come back to that when we make our calls.
Now the same morning, from the people who watch Treasuries all day.""",["https://www.youtube.com/watch?v=V5tNQFPoXi8"])
C("why","KF8QvAw60xE",146,"CME Group: 10-year notes hit a seven-week low as yields jump")
S("why","Four: the chips","""He called it the first year to finish above 5% since 2001. The Treasury's own numbers show 2000 closing at 5.12%, and you have to go back to 1999 to find a year that ended higher than this one. Either way, most people working on Wall Street today have never seen it.
The fourth driver is chips, and it has less to do with rates. The fund that tracks them lost 3.93%, and that's on top of 4.67% the week before.
Micron was the worst of the big names, down 10.54%. Two reasons, both on the record. A research firm called TrendForce said memory prices will rise only 3% to 8% early this year, after a long stretch of much bigger jumps. And the Pentagon took a Chinese memory maker, CXMT, off a blacklist, to follow a court ruling. That makes a cheaper rival look a little more welcome. By Tuesday, Micron had fallen seven days in a row.
The chip law is the background to all of it. It's in force now. It blocks the strongest AI chips from being sold to China, and it raises the fines. China has promised to answer, and it hasn't said how. Traders went looking for the likeliest answer, rare earth metals, and bid up the companies that mine them here.""",[SIX31,"https://www.fool.com/investing/2026/12/29/why-micron-stock-keeps-falling/","https://financefeeds.com/micron-mu-stock-665-wednesday-broadcom-results-tonight-fed-decision-bull-760-bear-601/",LAW,D28],[["SMH","pct",-3.93],["MU","pct",-10.54]])
S("why","Putting it in order","""Let me rank them. Interest rates were the main event, and two things pushed on them. Weak auctions early, and oil on Thursday. I'd put oil first, because the clock lines up so well. The Fed minutes come second. Chips were third, a real problem for one part of the market.
And there was a helper that made everything bigger. Thin trading, and a pile of options expiring on Thursday. We'll look at that under the hood.
Now back to the question from the top. Did something change, or did the market stop ignoring what was there? Here's how I see it. The 10-year was already over 5% two weeks ago. The Fed was already leaning toward more hikes. The Iran war has been going since February. None of that is new. What changed is that the excuses ran out. Cheaper oil had been the reason to relax about inflation, and on Thursday that reason disappeared in a few hours.
So last week's calm was partly borrowed. I said I couldn't prove it was an empty room. After this week, I'd say it mostly was.""",[SIX31,D29])

S("data","The reports: a record trade gap","""The scheduled reports. It was a light week, and most of them missed.
Monday, 8:30 AM. The goods trade deficit for November. That's the gap between what we buy from other countries and what we sell them. It came in at $162.7 billion, and forecasters wanted about $146 billion. That's the biggest on record.
Why so big? Mostly machines. We imported a record $181.5 billion of capital goods, and a lot of that is computers and chips for AI data centers. The strong dollar also makes our goods more expensive to everybody else.
The market yawned. But keep it in the back of your mind. A bigger trade gap subtracts from economic growth when they add up the quarter. Third quarter growth was 4.3%. The fourth quarter now starts with a weight tied to its leg.
The same morning, a survey of Texas factories fell to minus 1.9, from plus 6.8. Below zero means more of them are getting worse than getting better.""",[CAL,TRADE])
S("data","The reports: houses and factories","""Tuesday, 9:00 AM. Home prices for October. One government index fell 0.6% in a single month, when forecasters expected a dip of 0.1%. The other big one, which covers twenty cities, is up 2.4% from a year ago. Prices in general are up 3.7%. So after inflation, the average house is losing value. That's what a mortgage rate over 7% does, slowly.
Wednesday, 9:45 AM. The Chicago business survey came in at 53.9. It was 57.4 the month before, and forecasters wanted about 56. Above 50 still means growth, so that's a slowdown, and not a shrinking.
Thursday, 8:30 AM. New claims for unemployment, 188,000, about what was expected. That's low. Companies still aren't laying people off in any big way.
So here's the picture. Jobs are steady. Houses and factories are softening. And inflation won't come down to where the Fed wants it. If you run the Fed, that's a miserable set of cards. Everything you do to fix one problem makes another one worse.""",[CAL,SCHW,SIX31,"https://fourweekmba.com/next-cpi-report-january-13-2027/"])
S("data","What the Fed does next","""The next Fed decision is Wednesday, January 27. Traders put the odds of another quarter point hike around 85%. That would take the top of the range to 4.50%.
Between now and then there are two big reports. Jobs, this Friday. Consumer prices, Wednesday the 13th. If both come in hot, the talk will turn to half a point. If jobs come in weak, we find out how much pain the Fed is willing to watch.
Here's a money manager on what those hikes would do to regular people. He's talking about two or three more this year, and listen for where he thinks the pressure shows up first.""",["https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html",D30])
P("data","a7i3iyqKyMc","2:55","4:06","Schwab Network: what more hikes would do to housing and borrowers","And how are you looking at the Fed's role in all of this.","So we would see pressure on the consumer and on corporate America in terms of debt offerings.")

S("report","The jobs report: what it is","""Report of the week. The jobs report. Its real name is the Employment Situation, and it comes out on a Friday morning at 8:30, usually the first one of the month. This month it's January 8.
People think it counts everybody who got hired last month. It doesn't. It's really two separate surveys stapled together, and they ask two different groups of people.
The first survey asks businesses. How many people are on your payroll? That gives you the headline number, the one they shout on television. In November it was minus 6,000, so basically zero.
The second survey asks households. Did you work last week? If not, are you looking? That gives you the unemployment rate. In November it was 4.0%.
Did you catch that? Jobs went nowhere, and unemployment went down. People called that a contradiction. It isn't. Two surveys, two groups, two questions. Once you know that, half of the confusion on jobs day goes away.
One more thing it's not. It isn't a count of people. It counts jobs. If a man works days at a warehouse and nights delivering pizza, the business survey counts him twice. The household survey counts him once.""",[BLS,"https://blsmon1.bls.gov/news.release/empsit.tn.htm"],part="what")
S("report","The jobs report: who makes it","""Who makes it? The Bureau of Labor Statistics. It's part of the Labor Department, and it's run by career statisticians. It's paid for by your taxes. The people who call and visit the households work for the Census Bureau, under contract.
How do they keep it a secret? They treat it like cash. The number is locked down until 8:30 on the dot. A few top officials, like the president's economic advisers, get it the afternoon before, and they aren't supposed to say a word. Then it goes out to everybody in the world in the same second. Computers read it and trade on it before you could finish saying nonfarm payrolls.
Why should you trust it? Not because it's perfect. It's because they publish how they do it, they publish how wrong they could be, and they go back and fix it in public. I'd take an honest estimate that gets corrected over a confident number that never does. That's a decent rule for picking a boss, too.""",["https://www.bls.gov/opub/hom/ces/design.htm","https://blsmon1.bls.gov/news.release/empsit.tn.htm"],part="who")
S("report","The jobs report: how the number gets made","""Now how it's made. Each month they ask about 121,000 businesses and government offices, covering about 631,000 work sites. The question is about one pay period, the one that includes the 12th of the month. So if you got hired on the 20th, you don't exist until next month.
The household side talks to about 60,000 homes.
Then comes the math. Let me show you with easy numbers. Say that a town has 1,000 jobs, and you ask businesses that hold 300 of them. Last month they had 300. This month they have 303. That's up 1%. So you figure the whole town went up 1%, from 1,000 to 1,010. That's the idea.
But two things are missing. First, brand new businesses aren't on your list yet, and businesses that just died don't answer the phone. So the agency adds an estimate for those, called the birth and death model. Second, the seasons. Stores hire in November and let people go in January, every single year. If you reported the raw number, January would look like a disaster every time. So they adjust it, to show what's different from a normal January.
That's why the December and January reports are the trickiest of the year. The adjustment is biggest right when the real changes are biggest.""",["https://blsmon1.bls.gov/news.release/empsit.tn.htm","https://www.bls.gov/bls/empsitquickguide.htm"],part="how")
S("report","The jobs report: the part that changes later","""Here's the part most people skip, and it's the most important one. The number you hear on Friday is a first draft.
Not every business answers in time. So the agency keeps collecting, and it revises the last two months every time it reports. Last time was a good example. September had been reported as a gain of 60,000 jobs. It got cut to 3,000. October went from 165,000 to 144,000. Add it up, and 78,000 jobs that everybody had already celebrated were never there.
So the real news last month wasn't the minus 6,000. It was that the last three months together averaged about 47,000 new jobs. Before the cuts, the same three months looked like about 73,000.
There's also a margin of error. On any given month, the headline can be off by more than 100,000 in either direction, just from luck. So when a forecast says 67,000 and the number comes in at 50,000, that's not a miss. That's noise wearing a suit.
And one note for this Friday. They also update five years of the household numbers in this report. So don't be surprised if last year's unemployment rates move a little.""",[BLS,"https://blsmon1.bls.gov/news.release/empsit.tn.htm"],part="history")
S("report","The jobs report: where it came from","""A little history, because it explains why it's built this way.
The government started counting factory jobs during the First World War. Back then a job meant a factory job, more or less, so that's who they asked. The household survey came later, around 1940, at the end of the Great Depression. And there was a good reason for it. Nobody could agree on how many people were out of work. The guesses were millions of people apart. They were trying to fix a problem they couldn't measure.
So they came up with the question we still use. Not, do you have a job? But, did you do any work for pay last week? And if you didn't, did you go out and look for some in the last four weeks?
That second part matters more than people think. If a man gives up and quits looking, he isn't counted as unemployed. He just drops out of the count. So the unemployment rate can get better while things are getting worse.
That's why the same report has a line called participation. It's the share of adults who are working or looking. It was 61.8% in November. If that number falls and unemployment falls with it, don't clap yet.""",["https://www.bls.gov/opub/hom/ces/data.htm",BLS],part="history")
S("report","The jobs report: what it does to markets","""So what does it do to prices? The chain goes like this. Strong jobs mean people have money to spend, and that can keep inflation up. So traders expect higher rates. Yields rise, the dollar rises, and gold usually slips. Weak jobs run it backwards.
Stocks are the tricky one, because they've got two masters. A strong report is good for sales and bad for rates. Which one wins depends on what people are scared of that month. Right now they're scared of rates.
I counted it for you. I looked at eleven of last year's jobs days in the S&P. It closed higher on five of them, about flat on two, and lower on four. So a coin flip. The average move was about eight tenths of a percent, and an ordinary day last year moved seven tenths. So jobs day was hardly any bigger than a normal day.
But here's what the average hides. The three worst ones were down 1.33%, 2.64%, and 1.47%. Most of the time it's nothing, and now and then it's a hammer. And the 10-year yield fell after the last report, when jobs missed badly, by more than 5 basis points.
Eleven days is a tiny sample. Use it to lose the fear of the day, and don't use it to predict one.""",[GSPC,"https://finance.yahoo.com/quote/%5ETNX/history/"],part="effects")
S("report","The jobs report: how to read one on Friday","""Now how to read one. You'll need about three minutes, and you take it in this order.
First, the headline against the forecast. Forecasters polled by Reuters expect about 67,000. Anything between zero and 130,000 is close to what they expect, whatever the television says.
Second, revisions. Look at the last two months before you get excited about this one. A strong headline with big cuts behind it is a weak report.
Third, hourly pay. This is the one the Fed cares about most. Pay was up 3.0% from a year ago, and prices were up 3.7%. So the average worker is falling behind. If that pay number jumps, yields will jump too.
Fourth, the unemployment rate, and why it moved. It can fall because people found work. It can also fall because people quit looking. Only one of those is good news.
And here's the trap. The first move, in the first five minutes, is made by machines reading the headline. The second move, twenty or thirty minutes later, is made by people who read the rest. When those two disagree, I'd listen to the second one.""",[BLS,"https://www.youtube.com/watch?v=2RItTebv5C8"],part="read")
S("report","The jobs report: three practice runs","""Let's practice, so Friday isn't the first time you do it. I'll make up three reports, and you call them before I do.
Report one. 140,000 jobs. Pay up 0.4% for the month. The last two months revised up. What is it? Hot, all the way through. I'd expect yields and the dollar to rise, and stocks to have a hard morning, because it makes another hike more likely.
Report two. 140,000 jobs again. But pay is up only 0.2%, and the last two months are cut by 90,000. Same headline. Completely different report. Add the cut to the gain, and you've got 50,000 new jobs. If the market jumps on the headline, that jump could fade.
Report three. Minus 30,000 jobs, and unemployment goes up to 4.3%. Weak. The first reaction might be a rally in bonds, and maybe in stocks, because the Fed could stop. Then somebody asks the next question. If people are losing jobs, who's going to buy the stuff? Two weak reports in a row would be the first time that question gets serious.
See how you need at least three numbers to call it? Anybody who gives you a verdict off one number hasn't read it.
And a word for the trader in you. Spreads get wide and prices jump in those first seconds. Nobody says you have to be in there. Watching one jobs report closely, with a pencil, will teach you more than trading five of them.""",[BLS,CNBCF],part="read")
S("report","The jobs report: what it means for a store","""Let's bring it down to street level, because this report isn't only for traders.
In November, stores that sell sporting goods, hobbies and books cut 17,000 jobs. Delivery and courier companies cut 22,000. Hospitals added 8,000. That tells you who's nervous and who isn't.
If you manage people, here's how to use it. When unemployment is 4%, good workers have choices. You can't keep them with a speech. You keep them with a fair schedule, a boss who knows their name, and a reason to think they'll move up. And when pay is rising slower than prices, your team feels broke even when they got a raise. Knowing that doesn't put money in their pocket. It does change how you talk to somebody who's having a hard week.
That's the jobs report. Two surveys, one first draft, and a whole lot of people behind it.""",[BLS],part="life")
