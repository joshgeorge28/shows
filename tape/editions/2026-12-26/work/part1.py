CC24="https://mlq.ai/news/sp-500-hits-highest-close-since-nov-13-as-dow-gains-09-on-christmas-eve/"
ST24="https://www.stocktitan.net/articles/stock-market-today-live-december-24-2026"
ST23="https://www.stocktitan.net/articles/stock-market-today-live-december-23-2026"
TS22="https://pro.thestreet.com/stock-market-today/2026-12-22"
CNT="https://cnttrading.substack.com/p/daily-market-2026-12-22"
NSQ="https://www.newsquawk.com/headlines/us-market-wrap----stocks-gain-on-tech-rebound-despite-hot-leaning-pce"
TRUCE="https://www.cnbc.com/2026/12/23/trump-china-trade-truce-extension-bessent-greer.html"
ALJ="https://www.aljazeera.com/news/2026/12/25/china-accuses-us-of-weaponising-trade-as-trump-to-sign-chip-export-bill"
TNW="https://thenextweb.com/news/us-china-trade-truce-july-2027-chip-bill"
SPR="https://thenationalnews.com/future/technology/2026/12/22/nvidia-stock-sp-rating-aa-"
OIL22="https://www.cnbc.com/2026/12/22/oil-price-today-wti-brent-hormuz.html"
OIL24="https://admiralmarkets.com/analytics/traders-blog/oil-price-today-24-december-2026"
BEA="https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026"
HOB="https://hubbardobrieneconomics.com/2026/12/23/bea-confirms-strong-gdp-growth-as-headline-inflation-falls-and-core-inflation-rises/"
BRF="https://www.briefing.com/page-one"
CONF="https://finance.yahoo.com/economy/articles/us-consumer-confidence-retreated-december-150000829.html"
INVW="https://au.investing.com/news/stock-market-news/us-weekly-economic-data-growth-holds-housing-and-sentiment-weaken-93CH-4853726"
DOTS="https://www.bondsavvy.com/fixed-income-investments-blog/fed-dot-plot"
FEDHIKE="https://www.advisorperspectives.com/dshort/updates/2026/12/09/feds-interest-rate-decision-december-9-2026"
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

S("open","The week in one minute","""Good morning, Josh, and Merry Christmas. This is The Weekly Tape for the week of December 21 through December 24, 2026. A short week, three and a half days of trading, and a lot packed into it.
Here it is in three sentences. Congress sent the president a bill that limits chip sales to China, and chip stocks took their second beating of the month. Then Washington and Beijing stretched their trade truce by six months, and the rest of the market kept climbing without the chips. And the Fed's favorite inflation gauge came in at its highest yearly rate in three years, while the 10-year Treasury yield closed above 5% all four days.
Last weekend that would have sounded like a recipe for a bad week. The S&P 500 gained 1.78% instead, and closed Thursday at its highest level since the middle of November.
So here's our question for the show. When a market gets bad news and goes up anyway, is that strength, or is that just an empty room on a holiday? We'll look at both answers.""",[CC24,BEA,TRUCE],[["SPX","pct",1.78]])
S("open","How the show runs","""The plan. Scoreboard first. Then what really moved prices, with the evidence. Then the economic reports, and right after them something new, a full lesson on one report. This week it's PCE inflation, the one the Fed watches most.
Then the dollar, your futures, the big stock moves and earnings. After that, the other new piece, a deep dive on one company. We start with Nvidia, because this fall's whole story runs through it. We finish under the hood, with key levels, a chart lesson, the long-term corner, and next week.
Same ground rule as always. When I say something caused a move, I'll tell you how good the evidence is. When nobody knows, I'll say so. This is education, not financial advice, and nobody here will tell you to buy or sell anything.""")
S("open","Catching you up: the story so far","""Before we start, let me catch you up, in case the last few weeks are a blur.
All year there's been a war with Iran, and it squeezed the world's oil. Expensive oil pushed up inflation. So in September the Federal Reserve raised interest rates for the first time in three years. On December 9 it raised them again, by a unanimous vote, to a range of 4.00% to 4.25%.
Meanwhile the stock market had been carried by artificial intelligence, the chips and the data centers. The S&P 500 set its record on October 6, at 7,818.93. Then people started asking who pays for all that building when money is expensive. From that top to December 15, the S&P fell almost 12%, and Nvidia was cut in half.
Then came a sharp turn. In three days, the 16th through the 18th, the S&P gained back nearly 6%, with chips leading. That's where last week's show ended.""",[FEDHIKE,GSPC])
S("open","Catching you up: where we stand now","""So where does that leave us this morning? The S&P closed Thursday at 7,430.93. It has now made back 58% of what it lost in the fall. It's about 5% under the record.
Three words still explain nearly everything. Oil, rates, and AI. Oil has calmed down some, to about $81. Rates have not calmed down at all. And AI has split in two. The companies that make the chips had a rough week. The big companies that use them had a good one. Hold on to that split. It's the most important thing that happened, and most headlines missed it.
If you want one market to follow into Monday, follow the 10-year Treasury yield. It ended the week at 5.03%. Stocks have been ignoring it for two weeks. See if they still are. You don't need a position on to learn from that. You just need to look once in the morning and once at the close, and write down what each one did.""",[CC24,YF],[["US10Y","close",5.028],["CL","close",80.93]])

S("board","The scoreboard: stocks","""The scoreboard. Index futures are all the March contract, last Friday's close to Thursday's early close.
S&P 500 futures finished at 7,494.25, up 1.66%. Dow futures led the way, at 50,880, up 1.75%. Nasdaq futures closed at 28,272.50, up only 0.55%. And the Russell 2000, the small companies, closed at 2,719.50, up 0.45%.
Compare that with the week before. Then, the Nasdaq led by a mile and the Dow lagged. This week they traded places. The old, steady companies carried the market, and technology rode in the back seat.
And notice the small companies. A strong week usually brings them along. Less than half a percent isn't coming along. Small companies borrow more, and they borrow at rates that move, so a 5% world is hardest on them. That gap is a small piece of evidence that rates still matter, even on days when the S&P pretends they don't.""",None,[["ES","close",7494.25],["ES","pct",1.66],["YM","close",50880],["YM","pct",1.75],["NQ","close",28272.5],["NQ","pct",.55],["RTY","close",2719.5],["RTY","pct",.45]],board="markets")
S("board","The scoreboard: everything else","""Everything else. Gold closed at $3,646.70, down 0.85%. Silver closed at $42.75, down 0.89%. Crude oil finished at $80.93, up 0.3%. That sounds sleepy, but it was above $85 on Tuesday, so there's a story in there.
The dollar index eased to 106.06, down 0.22%. The 10-year Treasury yield rose about 5 basis points, to 5.03%. A basis point is one hundredth of a percent.
The VIX, the market's fear gauge, dropped to 14.82. Remember that number. Five weeks ago it was near 36. We'll count how rare that is later on.
And Bitcoin, one line. It's up about 7% on the week, close to $50,000, and still down 43% for the year.
Add it up. Stocks up, yields up, fear way down, gold down. That's a market that has decided the economy is fine and the danger has passed. Our job is to ask whether it checked.""",None,[["GC","close",3646.7],["GC","pct",-.85],["SI","close",42.753],["SI","pct",-.89],["CL","close",80.93],["CL","pct",.3],["DXY","close",106.06],["DXY","pct",-.22],["US10Y","bps",4.9],["VIX","close",14.82],["BTC","ytd",-43.0]])
S("board","Day by day","""Now walk through it with me, in S&P futures.
Monday, up 0.58%. A calm, friendly day. Carmakers and big internet names led. Chip equipment companies were already falling, because the House was about to vote on the export bill.
Tuesday, down 0.42%. The bill had passed, chips were hit hard, and the Nasdaq lost 1.29%. If you only watched the Nasdaq, it felt ugly. If you watched the Dow, it felt like nothing happened. The Dow was basically flat.
Wednesday, up 0.79%. The big inflation report came out at 8:30 in the morning. Stocks dipped for about an hour, then climbed all afternoon, and got one more push ten minutes before the close when the trade truce was announced.
Thursday, half a day, up 0.71%, and it closed near the high of the week.
So three up days and one small down day. The average day covered about 82 points from high to low. Over the four weeks before, it was 165. The market moved half as much and still made progress. After the month we just had, a trader would have felt that quiet right away.""",[YF,ST23],[["ES","pct",1.66]])

S("why","The big question","""So why did it move? Four things. One, the chip bill in Congress. Two, the trade truce with China. Three, a tug of war in oil. And four, something missing, which was fear, and most of the traders.
I want to take them in order and test each one the same way. Did the timing fit? Did the right stocks move? And what would prove it wrong?""",[ST23])
S("why","One: the chip bill","""Start with the bill. It's called the Export Controls Modernization Act. It keeps the most powerful AI chips away from China, it limits some of the next tier, and it also reaches the machines that make chips. On Monday the House passed it 331 to nothing. The Senate had already passed it without a single objection. You don't see votes like that very often.
Now look at who fell. On Tuesday, KLA lost 5.88%. Lam Research lost 5.78%. Applied Materials lost 5.6%. AMD lost 5.8%, and Nvidia lost 4.6%.
Here's why the first three got it worst. They don't sell chips. They sell the machines that make them, and China buys a lot of machines. By one count, China is about a third of sales at Lam and KLA, and about a quarter at Applied Materials. So the companies with the most to lose lost the most.
And while all that was going on, eight of the eleven sectors in the S&P were higher at midday. That's not a market selling off. That's a market changing its mind about one group.""",[TS22,CNT,"https://startupfortune.com/a-nvidia-chip-bill-hit-kla-applied-materials-and-lam-research-hardest/",ALJ])
C("why","jLjZOZsI-t8",110,"CME Group: Nasdaq futures snap a four-day streak on export worries")
S("why","Grading the chip evidence","""That was the exchange's own floor report from Tuesday. Notice he mentioned a second thing. The same day, S&P Global cut Nvidia's credit rating by one notch, to double A minus. We'll get to why in the company section. It matters here because Nvidia had two pieces of bad news on one day, so you can't pin its whole drop on the bill.
But the equipment makers had no such excuse. They got hit first and hardest, before Nvidia really moved, and on the day of the vote. The timing fits. The order of the losers fits. I'd call that strong evidence.
What would prove it wrong? If those stocks had bounced right back once the president started talking about a veto. Here's what they did on Wednesday. Nvidia jumped 4.36%, and won back most of its loss. Applied Materials gained 0.72%. Lam gained 0.67%. So the equipment names barely bounced. The market is treating the damage to them as real, and that makes the case stronger.""",[SPR,ST23,TS22])
S("why","Will he, won't he","""Now the president's part, because the words moved prices three days in a row.
On Tuesday, asked if he'd sign it, he said, we'll see. He told the Wall Street Journal that the bill could push these stocks down very substantially. At about two in the morning on Wednesday, he texted the same paper that it would likely set off a large trade war. Traders heard a veto coming, and chips rallied.
Then on Thursday, just after noon, he told NBC News he will sign it, and that he won't veto it. As of Thursday evening it wasn't on the list of signed bills. He has until January 1.
So look at the sequence. Wednesday's chip rally was built partly on hope for a veto. By Thursday afternoon that hope was gone. And the chip index slipped 0.9% on Thursday while everything else went up. That tells you some of Wednesday's gain was borrowed. It's a good lesson in general. A rally on something a politician might do is only as solid as his next sentence.""",[ST23,ST24,ALJ,TNW])
S("why","Two: the trade truce","""Second driver. On Wednesday, at 3:50 in the afternoon, the Treasury secretary and the trade representative announced that the truce with China runs another six months, to July 10. It was due to end January 10.
How do we know that moved prices? We can look at the clock. S&P futures were at 7,435 just before it, and 7,441 a few minutes later. Nasdaq futures jumped about 45 points in that same window. Rare earth miners, the American companies that do well when China cuts off supply, dropped within a minute. Critical Metals was up 36% on the day before the news. It closed up 14%.
That's as clean as evidence gets. A known minute, and opposite moves in exactly the stocks that should move opposite.
But now the size. The S&P had already gained most of its day before 3:50. The truce added a little on Wednesday, and probably helped Thursday's open. So it's a real cause, and a smaller one than the headlines made it sound.
One warning label. The truce covers tariffs. Officials say it doesn't cover the chip bill, and China has promised what it calls resolute countermeasures if that bill becomes law.""",[ST23,TNW,TRUCE,ALJ])
S("why","Three: the oil tug of war","""Third, oil. This one had two chapters.
Tuesday, crude jumped 3.27%, and touched $85.08. Yemen's Houthis said they had hit Saudi energy sites, including Aramco facilities in Riyadh. The same day, Iran's Revolutionary Guard said four tankers were on fire near the Strait of Hormuz.
Wednesday, it gave all of it back, down 3.62%. The president said there was no immediate plan for new action against Iran. On top of that, the government's count showed American crude in storage went up by 828,000 barrels, when it was expected to fall.
So by Thursday, crude was $80.93, almost exactly where it began. Two big days that canceled out. If you only looked at the weekly number, you'd say nothing happened in oil. Somebody who traded it would tell you a very different story.""",[OIL22,OIL24],[["CL","high",85.08],["CL","close",80.93]])
P("why","Ve85raN1hXM","0:43","2:17","Schwab Network: why oil and diesel eased into Christmas","We've got oil closer to $80 a barrel.","So I wouldn't be surprised to see diesel fuel cross below $4.50 a gallon middle of the year.")
S("why","Four: the missing fear","""Diesel under $5 is worth more to the average trucker than anything the S&P did this week, and cheaper fuel is the friendliest thing that could happen to inflation. He runs a propane trade group, so weigh that, but the price is the price.
Fourth driver, the quiet. This is the one I can't prove, so I'll label it that way. Volume was thin. One market reporter on the floor said Wednesday's volume in S&P futures was among the lowest of the whole year. Last week's record options expiration was behind us. And with fear dropping, people who had bought protection let it go, and that tends to lift prices a little by itself.
Put together, that gives you a market that drifts up unless something pushes it down. The chip bill pushed on one group. Nothing pushed on the rest.
What would prove me wrong? If heavy volume comes back in January and prices keep climbing just the same, then this was real demand all along, and not just an empty room.""",[ST23,"https://www.youtube.com/watch?v=WMKfm5q9lm8"])
S("why","Putting it in order","""Let me rank them. The chip bill was the biggest single force, but only for one corner of the market. For everything else, the biggest force was the absence of bad news plus a holiday drift. The truce comes third, and it was real but small. Oil was loud and ended up nowhere.
Now go back to the question from the top. Strength, or an empty room? Here's one point for strength. Chips are the heart of this market, the fund that tracks them lost 4.67%, and the S&P still gained almost 2%. A month ago that couldn't have happened. When chips fell in November, everything fell. This time the money moved to other stocks instead of leaving.
And here's the point for the empty room. It took place in three and a half days, at Christmas, on thin volume. You don't grade a boxer on shadow boxing. January is when the other fighter shows up.""",[YF],[["SMH","pct",-4.67],["SPX","pct",1.78]])

S("data","The reports: a worried shopper","""Now the scheduled events. What was expected, what came out, and what the market did.
Tuesday, 10:00 AM. Consumer confidence for December. Forecasters expected about 101.6. It came in at 92.2, down from 102.4 in November. That's a big miss. The part that asks about the next six months fell to 73.8. The people who run the survey say that under 80 has often been a warning sign of recession.
So what did markets do with it? Almost nothing. The 10-year yield ended Tuesday right where it started. Traders were busy with chips.
Why the shrug? Because lately people have been telling surveys that they feel terrible, and then going out and spending anyway. The survey was also taken from December 1 through the 16th, which was the worst stretch for stocks. So it measured people's mood at the bottom. I'd watch the January number. If stocks are back up and confidence isn't, then the worry is about jobs and prices, and that would be a different animal.""",[CONF,INVW],[["US10Y","close",5.028]])
S("data","The reports: Wednesday morning","""Wednesday, 8:30 AM, everything landed at once.
Economic growth for the third quarter, the final count, 4.3% a year. Exactly as expected, and up from 2.2% in the spring. That's a strong number.
New claims for unemployment, 181,000. Forecasters had around 190,000. Lower is better. Very few people are being laid off.
Then a weak spot. Orders for durable goods, the big things meant to last, like machines and planes. They fell 1.6% in November, and forecasters wanted a drop of about half that or less. The part economists watch, business equipment without aircraft, fell 1.5%. And at 10:00 AM, new home sales came in at a yearly pace of 562,000, about 26% lower than a year ago.
So the shopper and the job market are fine. Factories and housing are not. That's what higher interest rates look like in real life. They don't hit everybody. They hit whoever needs a loan.""",[BRF,INVW,ST23])
S("data","The reports: the one everyone waited for","""And in that same minute, the big one. Core PCE, the Fed's inflation gauge without food and energy. For the month, up 0.2%, right on the forecast. For the year, 3.4%. The month before it was 3.3%. That's the highest since November of 2023, and the Fed's goal is 2%.
We'll take that report apart in the next section. Here's just the first reaction. S&P futures were near 7,400 before the number, and about 15 points lower twenty minutes later. Gold slid from about $3,618 to around $3,589 by ten o'clock. The dollar ticked up. So the first move said, higher rates, and I don't like it.
Then it all reversed. By the close the S&P was up 0.79% and gold was up 0.31%. The first hour was wrong about the day. It often is.
Here's how the bond pit saw it that same morning.""",[BEA,HOB],[["ES","pct",1.66]])
C("data","cYXItntwonk",132,"CME Group: Treasury futures hit a two-and-a-half-week low on the data")
S("data","What it did to the Fed's odds","""He said the core number was a tick higher than expected. To be exact, the monthly number matched the forecast. It was the yearly rate that some forecasters had a tenth lower.
Now, the Fed. Before the report, traders saw about an 85% chance of another quarter point hike on January 27. After the report, about 85%. So a report the whole week was built around changed the odds by roughly nothing.
That's worth understanding. Markets don't move on whether news is good or bad. They move on whether it's different from what's already in the price. A hike in January was already in there. To move the odds, this report needed to be shocking, and it was only stubborn.
The Fed's own forecast points the same way. The middle estimate has two more hikes in 2027. And here's a detail for your calendar. The next PCE report comes out January 28, the day after the Fed decides. So the January decision will lean on the jobs report on January 8, and on consumer prices on January 13.""",[HOB,DOTS,"https://www.regardsofwallstreet.com/news/fomc-minutes-december-30-2026-what-time-january-hike"])
