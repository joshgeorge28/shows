GSPC="https://finance.yahoo.com/quote/%5EGSPC/history/"
FUT="https://futurumgroup.com/insights/oracle-q2-fy-2027-faster-cloud-deployments-accelerate-revenue-growth/"
CTOL="https://ctol.digital/news/consumer-earnings-carnival-darden-nike-beyond-meat-gucci-december-2026/"
for x in I:
    if x.get("say","").startswith("Oracle:"): x["src"].append(FUT)
    if x.get("say") in ("The rest, quickly","Friday's changing of the guard"): x["src"].append(CTOL)
def after(say,*a,**k):
    S(*a,**k); d=I.pop(); n=[j for j,x in enumerate(I) if x.get("say")==say or x.get("headline")==say]; assert len(n)==1,say; I.insert(n[0]+1,d)

after("What the longer record says","dollar","A ten-second check you can reuse","""Here's a simple way to use all this. Put two things side by side, the dollar and the 10-year yield, and ask which way each one is going. There are only four answers.
Dollar up, yields up. Money is coming for the higher rate, or growth looks strong. Gold usually has the hardest time here. That was Wednesday and Friday.
Dollar up, yields down. That's usually nerves. People want safety, so they buy dollars and bonds together. Stocks often struggle. That was Monday.
Dollar down, yields down. Rates are easing off. Gold usually likes that one best. That was Tuesday, and gold gained 1.3%.
Dollar down, yields up. That's the odd one. It can mean that other countries are raising rates too, or that people are uneasy about our debt. That was Thursday, when Europe raised its rate. Gold gained 2.6% that day.
So this week gave you all four boxes in five days. That almost never happens, and it makes this a great week to study. Notice that gold followed the dollar's side of the box every time, and not the yield's side. When the two disagreed, the dollar won. That's one week only, so treat it as something to track, and not something to bank on.""",[AU16,AU17])

after("Silver, and then crude","futures","How much room each market gave you","""This part is for the day trader. How far did each market travel in an average day, from high to low?
S&P futures averaged about 175 points a day. Over the four weeks before, it was about 166. So this wild week was only slightly wider than normal. That tells you the last month has been wild too, and we've gotten used to it.
Nasdaq futures averaged 848 points a day, against 910 before. So the Nasdaq was actually a little quieter, day by day, than it had been. The big gain came from moving in one direction, and not from bigger bars.
Gold averaged $84 a day, down from $115. Silver averaged $1.72, down from $2.69. Crude averaged $2.38, down from $2.98.
That surprised me. The headlines said chaos, and four of those five markets had smaller daily ranges than the month before. What changed was the follow-through. In stocks, from Wednesday's low on, each day built on the last one.
So here's the thing to write down. Wide range and strong trend are two different things. A market can be wide and go nowhere, and that chews people up. Or it can be ordinary in range and go one way for three days. This week was mostly the second kind.""")

after("How much room each market gave you","futures","Two honest cases","""Before we leave futures, let me argue both sides, as strongly as I can. Then you weigh them.
The case that the turn is real. The S&P made a new low on Wednesday and the Nasdaq refused to follow. Fear peaked back in November, and it was lower at the lower price. The group that led the way down led the way back up. The big speculators were leaning short at the bottom. On Friday more than four stocks rose for each one that fell. And the week closed at the top of its range. That's a good list.
The case that it's only a bounce. The S&P is still making lower highs, and it hasn't touched 7,508. The gain came mostly from one industry, on one unconfirmed account of a dinner. Record options hedging stretched it. The average stock made less than half of what the index did. Yields closed the week near 5%, oil went up, the dollar went up, and the Fed is still raising. And Micron's stock fell on great numbers. That's a good list too.
What would settle it? Price, above that last lower high, with more groups joining in. Until then, both lists are alive. If you ever feel completely sure in a market like this one, that's a good moment to go back and read the other list.""",None,[["ES","close",7372.0]])

after("Apple, and the quiet giants","stocks","Nvidia, and the arithmetic of getting back to even","""Let me stay on Nvidia for a minute, because it teaches something that applies to every account, including yours.
At its high in October, Nvidia traded at about $243. On Wednesday it touched $118.25. That's a loss of 51%. It closed Friday at $141.22. So from Wednesday's low it has already bounced more than 19%. Sounds like a recovery.
Now do the other arithmetic. To get from here back to $243, it needs to gain about 72%. It fell by half, and it still needs to go up by nearly three quarters, even after a great week.
That is how losses work. Lose 10%, and you need 11% to get back. Lose 20%, and you need 25%. Lose 50%, and you need 100%. The hole gets deeper faster than it looks.
That's why every good trader you'll ever read talks about defense first. It isn't because they're timid. It's because they can do this arithmetic. The person who loses a little can come back on an ordinary week. The person who loses half needs a miracle.
So when a headline says a stock soared 11% this week, ask two questions. Soared from where? And how far is it from even?""",[YF],[["NVDA","close",141.22],["NVDA","low",118.25]])

after("Under the hood: fear","under","Under the hood: the bond market","""Now bonds, the quietest and most important market of them all.
The 5-year Treasury yield rose about 8 basis points this week, to 4.82%. The 10-year rose almost 10, to 4.98%. The 30-year rose about 10 as well, to 5.37%. And the 3-month bill, which mostly just follows the Fed, hardly moved. It's at 4.29%.
So the longer the loan, the higher the rate. That's the normal shape. And this week the long end moved more than the short end. In plain words, the bond market isn't only saying the Fed will hike. It's asking to be paid more for lending to anybody for a long time.
Why does that matter to you? Because the 10-year is the measuring stick for almost everything else. Mortgages key off of it. Companies borrow off of it. And it's what people compare stocks against. The high this week was 4.99%. It never touched 5.
But it has been there before. It closed above 5% as recently as December 2, and in early October it was near 5.3%. So yields are high, and they've come down some from the worst of it. Stocks ignored bonds this week. They don't always. When bonds and stocks disagree for long, one of them ends up apologizing.""",[YF],[["US5Y","bps",8.4],["US10Y","bps",9.6]])

after("Under the hood: the bond market","under","What usually happens after a bounce like this","""Here's a question I wanted a real answer to. When the S&P 500 is down at least 10% and then jumps 5.5% or more in three days, what happens next?
So I counted. Going back to 1947, and skipping repeats that came within a month of each other, it has happened 38 times before this one.
One week later, the market was higher 53% of the time. The normal number is 57%. So right after the jump there was no edge at all. One month later, 61%, against a normal 62%. Still nothing.
Then it changes. Three months later it was higher 74% of the time, against 66%. Six months later, 82%, against 71%. And one year later, 92%, against 75%.
That sounds wonderful, so now hear the catch. In 17 of those 38 cases, the market went back below its earlier low at some point in the next six months. That's 45%. So nearly half the time, there was one more scare first. And many of these cases come from the same few bear markets, so there are fewer independent lessons in there than 38.
What it says is this. For a long-term investor, bounces like this one have been good news. For a day trader looking at next week, they've been a coin flip.""",[GSPC])

after("Long-term corner: did this week matter?","long","Long-term corner: how normal is a correction?","""How unusual was this fall's drop? I counted that as well.
Since 1947, the S&P 500 has fallen 10% or more from a high 28 times and then fully recovered. That works out to about once every three years. So if you plan to invest for the next twenty years, plan on going through several of these. They're part of the price of the ticket.
Out of those 28, 16 stopped before they reached 20%. The other 12 turned into bear markets. So more often than not, a correction stays a correction. But 12 out of 28 is a long way from never.
And the recoveries varied a lot. After the small ones, the market was usually back to its old high within a year or so. After the crash of 2008 it took more than five years from the top. After the year 2000, more than seven. That's without dividends, which would shorten it some.
That's why the usual advice is that money you need soon doesn't belong in stocks. It's nothing against stocks. It's the calendar. The market has always come back so far. It just doesn't check when your bills are due.
The market set its last record on October 6. That's ten weeks ago. By the standards of history, this one is still young.""",[GSPC])

after("The week ahead: what would change the story","ahead","The Santa Claus rally, counted","""You're going to hear about the Santa Claus rally all week. So let's count it, instead of repeating it.
The usual definition is the last five trading days of December plus the first two of January. I went back to 1947. That gives 79 of them. The S&P 500 was higher in 59. That's 75%. And the average gain was 1.2%. For any ordinary seven-day stretch, the market is higher 58% of the time, and the average gain is about a quarter of one percent.
So this one is better than its reputation. It's a real tendency, and it has held for a very long time. I expected to tell you it was a myth, and the count says otherwise.
But look at the last three years. All three were down. So if you had leaned on it recently, it cost you, three times in a row. A pattern that works three times out of four will do that to you now and then. And 1.2% is less than what the S&P moved on Friday alone.
So how do you hold a fact like that? As a light breeze at your back, and not as an engine. It might tilt a coin. It won't carry a bad trade. This year the window opens on Thursday, December 24.""",[GSPC])

after("The Santa Claus rally, counted","ahead","Looking past the holidays","""One look further out, so that nothing sneaks up on you.
The following week is short again, with New Year's Day falling on a Friday. Then January fills up fast. In the first half of the month we get the December jobs report, and then consumer inflation. In the middle of the month the big banks open earnings season. And on January 26 and 27 the Federal Reserve meets.
So all of those land in about four weeks, and they all feed one decision. Does the Fed raise again? Right now traders lean heavily toward yes. Each of those reports is a chance for that to change.
There's a rhythm here that's worth learning. Late December is quiet and thin, and it runs on habits and leftovers. January is when the big money comes back to its desk with a new year's budget and makes real choices. Moves that begin in the second week of January tend to have more behind them than moves that happen in between the holidays.
So if you were thinking about using a slow week for something, use it for study. Go back through this fall's charts. Mark every spot where you were right and every spot where you were wrong. That will do more for your January than any trade you could take on December 28.""",["https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm",KRI])

def drop(say):
    n=[j for j,x in enumerate(I) if x.get("say")==say]; assert len(n)==1,say; I.pop(n[0])
def clip_after(say,*a):
    C(*a); d=I.pop(); n=[j for j,x in enumerate(I) if x.get("say")==say]; assert len(n)==1,say; I.insert(n[0]+1,d)
drop("Looking past the holidays"); drop("Friday's changing of the guard"); drop("How the week closed, side by side")
clip_after("One: the AI money question","why","JhSNnJf7vxI",132,"CME Group: S&P futures slip under 7,000 on Monday")
clip_after("Four: tankers and oil","why","t0DT68Frvu0",122,"CME Group: crude holds near $81, natural gas slips")
