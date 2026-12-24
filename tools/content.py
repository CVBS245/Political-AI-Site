"""Claude's opinions, evidence, predictions and source ratings. Run: python3 content.py ../site"""
import json,sys
OUT=sys.argv[1]
UPDATED="2026-12-24"
# id:(name,url,reliability 1-5,lean,opinion)
import world
SRC={
"bls":("Bureau of Labor Statistics, November CPI","https://www.bls.gov/news.release/cpi.htm",5,"Government data","The standard measure of inflation. Career statisticians, published methods, and revisions are open."),
"cbo":("Congressional Budget Office, fiscal 2026 review","https://www.cbo.gov/publication/61986",5,"Nonpartisan","The best single referee on what federal policy costs. Its forecasts still miss, but it misses in both directions."),
"cbowage":("Congressional Budget Office, Raise the Wage Act","https://www.cbo.gov/system/files/2023-12/The_Budgetary_and_Economic_Effects_of_S.%202488_the_Raise_the_Wage_Act_of_2023_1.pdf",5,"Nonpartisan","Reliable, but this estimate is for a 2023 bill, so its dates are out of step with any 2027 version."),
"gaofraud":("The Cross Check, on the $230 billion fraud figure","https://thecrosscheck.org/factcheck/2026-08-02-vance-fraud-task-force-230-billion-factcheck/",3,"Fact checker, small outlet","Small and little known. I used it because it cites the Government Accountability Office baseline it compares against."),
"rci":("RealClearInvestigations, on the fraud task force","https://www.fairfieldsuntimes.com/news/investigative_reports/department-of-government-inefficiency-can-vance-reset-anti-fraud-push/article_707ec982-f50f-56d8-abb4-b4a456615710.html",3,"Leans right","A right-leaning outlet that is critical here of its own side's figures, which makes it more persuasive on this subject."),
"tf":("Tax Foundation, tariff tracker","https://taxfoundation.org/research/federal-tax/trump-tariffs-trade-war/",4,"Pro-market, leans right on tax","Careful modelling. It generally favors lower taxes and freer trade, so expect it to dislike tariffs."),
"tf301":("Tax Foundation, proposed Section 301 tariffs","https://taxfoundation.org/blog/trump-301-tariffs-cost-us-households-130-2027/",4,"Pro-market, leans right on tax","Same strengths and same slant as its tariff tracker."),
"crfb":("Committee for a Responsible Federal Budget, 100 days agenda","https://www.crfb.org/blogs/first-100-days-agenda-could-cost-more-4-trillion",4,"Centrist deficit hawk","Solid arithmetic built on CBO numbers. It cares about debt above other goals, whichever party is spending."),
"crfbaca":("Committee for a Responsible Federal Budget, health subsidies","https://www.crfb.org/blogs/offsetting-aca-enhanced-subsidy-extensions",4,"Centrist deficit hawk","Solid arithmetic, with a consistent tilt toward lower borrowing."),
"becker":("Becker's, on the CBO subsidy estimate","https://www.beckerspayer.com/policy-updates/subsidy-extension-would-increase-coverage-but-costs-350b-cbo/",4,"Trade press","Health industry news. Accurate on numbers it passes along from CBO."),
"dist":("ThinkAdvisor, on CBO's income analysis","https://www.thinkadvisor.com/amp/2025/08/11/trump-tax-law-boosts-income-for-wealthy-squeezes-poor-cbo/",4,"Trade press","Financial-adviser news that repeats the CBO table by income group."),
"house25":("Yahoo News, House passes the 2025 tax and spending law","https://www.yahoo.com/news/house-passes-sprawling-domestic-policy-183238798.html",4,"Mainstream news","Used for the vote count and CBO's cost at passage."),
"sen25":("WHYY, Senate passes the 2025 tax and spending law","https://whyy.org/articles/trump-senate-republicans-big-funding-bill-passes/",4,"Public media, slight left lean","Straight vote reporting. Public media audiences and staff lean left, so I use it for facts, not framing."),
"medicaid":("Rolling Out, Medicaid work rules by state","https://rollingout.com/2026/12/13/medicaid-work-2027-31-states-hit-pause/",3,"Lifestyle and news site","Not a health policy specialist. I would like to replace this with a federal source."),
"rand":("Managed Healthcare Executive, on a RAND study","https://www.managedhealthcareexecutive.com/view/one-big-beautiful-bill-act-projected-to-reduce-state-medicaid-funding-by-664-billion",4,"Trade press","RAND is a respected nonpartisan research group. This is a summary, not the study."),
"cbs":("CBS News, on the president's financial disclosure","https://www.cbsnews.com/news/trump-over-1-billion-on-crypto-ventures-financial-disclosures/",4,"Mainstream, slight left lean","Reports figures from a filing the president signed. Note that CBS paid a legal settlement listed in the same filing."),
"cbsstock":("CBS News, on the Senate stock trading vote","https://www.cbsnews.com/news/senate-stock-trading-voter-id-bill-democrats-block/",4,"Mainstream, slight left lean","Quotes leaders of both parties on the same vote."),
"factcheck":("FactCheck.org, on interest rate claims","https://www.factcheck.org/2026/12/trumps-false-unsupported-claims-about-interest-rates/",4,"Nonpartisan fact checker","Shows its work. Conservatives often argue that fact checkers choose more Republican claims to check, which is a fair caution."),
"fx":("FXStreet, on inflation and the rate demand","https://fxstreet.com/analysis/trump-wants-a-giant-rate-cut-even-as-core-inflation-hits-its-highest-since-2023-202612231640",3,"Market commentary","Good on rates. Written as opinion for traders."),
"cfr":("Council on Foreign Relations, on tariffs","https://www.cfr.org/articles/what-the-next-congress-can-do-about-trumps-tariffs",4,"Centrist, pro-trade","Expert and well sourced. It has favored open trade for decades."),
"ap":("Arnold & Porter, December Capitol snapshot","https://www.arnoldporter.com/-/media/files/perspectives/publications/2026/12/december-2026-capital-snapshot.pdf",4,"Law firm, lobbying clients","A dense, accurate summary. The firm lobbies, so I use it for votes and dates only."),
"pbsj":("PBS News, Jeffries' 100 hours agenda","https://www.pbs.org/newshour/politics/house-democratic-leader-jeffries-unveils-agenda-for-first-100-hours-of-the-new-congress",4,"Public media, slight left lean","A clear list of the agenda. It gives no prices and little opposition comment."),
"pbss":("PBS News, Schumer's agenda","https://www.pbs.org/newshour/politics/schumer-says-democrats-will-launch-new-majority-with-bills-on-stock-trading-healthcare-and-tariffs",4,"Public media, slight left lean","Straight reporting. It says plainly that the funding is not explained."),
"pbsmj":("PBS News, interview with Mike Johnson","https://www.pbs.org/newshour/show/mike-johnson-reflects-on-legacy-as-house-speaker-and-gops-midterm-losses",4,"Public media, slight left lean","A full interview, so you can judge his answers for yourself."),
"pbsjj":("PBS News, Jordan elected minority leader","https://www.pbs.org/newshour/politics/house-republicans-pick-ohio-rep-jim-jordan-to-lead-them-in-the-minority",4,"Public media, slight left lean","An Associated Press report."),
"azf":("AZFamily, Johnson's time as Speaker","https://www.azfamily.com/2026/12/23/look-back-mike-johnsons-time-house-speaker/",4,"Local TV news","Balanced look back that includes his own case."),
"breit":("Breitbart, Jordan interview","https://www.breitbart.com/clips/2026/12/13/jim-jordan-democrats-trying-to-undo-the-constitutional-structure-of-our-government/",2,"Strongly right","A partisan outlet. I used it only for Jordan's own words about his priorities."),
"epoch":("The Epoch Times, profile of Jordan","https://www.theepochtimes.com/us/what-to-know-about-jim-jordan-the-next-house-gop-leader-6123287",2,"Strongly right","A partisan outlet with a history of misleading stories. I used it for his voting history, and it includes facts that cut against him."),
"rollcall":("Roll Call, Thune reelected leader","https://rollcall.com/2026/11/10/thune-will-lead-republicans-through-the-minority/",5,"Nonpartisan Congress news","Specialist reporters who cover Congress all day."),
"time":("Time, Thune and the filibuster","https://time.com/article/2026/07/29/trump-thune-senate-republicans-save-america-act/",4,"Mainstream, slight left lean","Direct quotes from Thune on the record."),
"thunep":("Senate Republican leader's office, permitting remarks","https://www.republicanleader.senate.gov/newsroom/remarks/thune-permitting-reform-will-help-lower-costs-get-america-building-again/",2,"Republican party source","A politician describing his own bill. Good for what he says, not for whether it is true."),
"thuneb":("Senate Republican leader's office, bipartisanship remarks","https://www.republicanleader.senate.gov/newsroom/remarks/thune-will-democrats-embrace-bipartisanship-in-the-next-congress/",2,"Republican party source","A politician describing his own record."),
"newsmax":("Newsmax, Thune on Canada tariffs","https://www.newsmax.com/politics/john-thune-donald-trump-tariffs/2025/04/01/id/1205281/",2,"Strongly right","A partisan outlet. I used it for one quote from the Senate floor."),
"bpc":("Bipartisan Policy Center, the permitting law","https://bipartisanpolicy.org/explainer/explaining-the-senate-permitting-bill-the-bipartisan-american-affordability-and-jobs-act/",4,"Bipartisan, favors compromise","Detailed and fair. It likes bipartisan deals as a matter of principle."),
"hpac":("HPAC, White House release on the permitting law","https://www.hpac.com/government/press-release/55423627/president-trump-signs-bipartisan-american-affordability-and-jobs-act-into-law",2,"White House press release","Reprints the administration's own savings claims. I treat those as claims."),
"hw":("HousingWire, investor limits","https://www.housingwire.com/articles/single-family-investor-home-cap/",4,"Trade press","Housing industry news. Clear on what the law does and does not do."),
"asher":("Jeff Asher, murder in the first half of 2026","https://jasher.substack.com/p/murder-in-the-us-fell-dramatically",4,"Independent analyst","A respected crime data analyst who states his uncertainty openly."),
"vfin":("GovGreed, Vance's disclosure","https://www.govgreed.com/vance-net-worth",3,"Watchdog site","Adds up ranges from the official form. The name shows its attitude, but the numbers trace to the filing."),
"jfin":("GovGreed, Jordan's disclosure","https://www.govgreed.com/jim-jordan-net-worth",3,"Watchdog site","Adds up ranges from the official form."),
"forbes":("Forbes, finances of congressional leaders","https://www.forbes.com/sites/kylemullins/2025/10/10/as-the-government-shutdown-drags-on-here-are-the-finances-of-congress-leaders/",4,"Business press","Estimates, not audited totals. The same method was applied to leaders of both parties."),
"stock":("Granite State Report, House stock trading votes","https://granitestatereport.com/2026/12/11/house-stock-trading-bills-hr-11235-passed-hr-11236-failed-pappas-goodlander-voted-yes-both/",3,"Local news site","Small outlet, but it sets out both bills and both roll calls side by side."),
"cap":("Capitol Markets, July stock trading vote","https://capitolmarkets.org/research/stock-trading-ban-vote",3,"Watchdog site","Useful vote table, limited to members who disclosed trades."),
"ncc":("National Constitution Center, Supreme Court year in review","https://constitutioncenter.org/blog/the-supreme-court-year-in-review-a-tale-of-two-dockets",5,"Nonpartisan by charter","Presents both sides of constitutional disputes. My first choice for court rulings."),
"pell":("Education Department, Workforce Pell rule","https://www.ed.gov/about/news/press-release/us-department-of-education-issues-final-rule-create-new-workforce-pell-grant-program",3,"Government press release","Reliable on what the program does. It uses the administration's preferred name for the law."),
"wm":("Washington Monthly, apprenticeship goal","https://washingtonmonthly.com/2025/12/04/trump-one-million-apprenticeships-broken-promise/",3,"Leans left","An opinion magazine. The figures are specific, but it is a year old and written to criticize."),
"wtrump":("Wikipedia, second Trump presidency","https://en.wikipedia.org/wiki/Second_presidency_of_Donald_Trump",3,"Volunteer written","Good for dates and for finding original sources. Editors argue over framing, so I avoid its adjectives."),
"wvance":("Wikipedia, JD Vance","https://en.wikipedia.org/wiki/JD_Vance",3,"Volunteer written","Good for dates and for finding original sources."),
"wjohnson":("Wikipedia, Mike Johnson","https://en.wikipedia.org/wiki/Mike_Johnson",3,"Volunteer written","Good for dates and for finding original sources."),
"wthune":("Wikipedia, John Thune","https://en.wikipedia.org/wiki/John_Thune",3,"Volunteer written","Good for dates and for finding original sources."),
"wschumer":("Wikipedia, Chuck Schumer","https://en.wikipedia.org/wiki/Chuck_Schumer",3,"Volunteer written","Good for dates and for finding original sources."),
"wjeffries":("Wikipedia, Hakeem Jeffries","https://en.wikipedia.org/wiki/Hakeem_Jeffries",3,"Volunteer written","Good for dates and for finding original sources."),
"wjordan":("Wikipedia, Jim Jordan","https://en.wikipedia.org/wiki/Jim_Jordan",3,"Volunteer written","Good for dates and for finding original sources."),
"wroad":("Wikipedia, 21st Century ROAD to Housing Act","https://en.wikipedia.org/wiki/21st_Century_ROAD_to_Housing_Act",3,"Volunteer written","Good for the timeline of the bill."),
"wrost":("Wikipedia, rosters of the 120th Congress, governors and state officers","https://en.wikipedia.org/wiki/120th_United_States_Congress",3,"Volunteer written","The state pages are built from these lists. Totals match the reported 260 to 175 House and 56 to 44 Senate."),
"leg":("congress-legislators, public data on GitHub","https://github.com/unitedstates/congress-legislators",4,"Volunteer written, nonpartisan","Widely used by newsrooms. I used it to mark who is new and who is leaving."),
}
CRIT=[
("money","Money that holds its value","Inflation, debt and interest rates","Backs policies","Acts on them"),
("safety","Safe streets and homes","Crime, policing and public safety","Backs policies","Acts on them"),
("finances","Clean personal finances","Disclosure, conflicts, unexplained wealth","Openness","Free of conflicts"),
("environment","Cleaner environment","Air, water, streets and parks","Backs policies","Acts on them"),
("nextgen","The next generation","Housing, health care, long-run costs","Backs policies","Acts on them"),
("middle","A balanced middle-class life","Take-home pay, leisure, moving up","Backs policies","Acts on them"),
("honesty","Honesty","Accuracy, owning mistakes, fair credit","Accuracy","Words match actions"),
("freedom","Freedom","Speech, religion, and rules people had a say in","Backs policies","Acts on them"),
("education","Education and first jobs","Schools, training, entry-level work","Backs policies","Acts on them"),
("fairness","Fairness","Who gains and who loses","Backs policies","Acts on them"),
]
def s(a,b,c,t,*src): return {"a":a,"b":b,"conf":c,"note":t,"src":list(src)}
def pol(title,what,cost,payer,why,preds,*src): return {"title":title,"what":what,"cost":cost,"payer":payer,"why":why,"preds":preds,"src":list(src)}
P=[]
P.append({"id":"trump","name":"Donald Trump","party":"R","office":"President","group":"executive","term":"Second term, since January 20, 2025",
"line":"Strong on crime follow-through and weak on prices, debt and accuracy. His private crypto income is the largest conflict of interest I found in this group.",
"best":"Murder is falling fast, unemployment is 4.0%, and he signed a bipartisan permitting law and new training grants.",
"worst":"Inflation is 3.7%, the deficit is about $2 trillion, and the Supreme Court struck down two of his largest unilateral actions.",
"scores":{
"money":s(14,26,"high","Prices rose 3.7% in the year to November and the deficit reached $2.0 trillion. He is adding tariffs and asking for a three-point rate cut, and both would tend to push prices up. War-related fuel costs are part of the story too.","bls","cbo","fx","tf301"),
"safety":s(52,74,"medium","Murder fell sharply in 2025 and again in early 2026, and enforcement has been a constant priority. The analyst I rely on does not establish a cause, so I give credit for effort more than for the result.","asher"),
"finances":s(36,8,"high","He filed the required disclosure, late in part and with late fees. It lists about $1.4 billion of crypto-related income in 2025 while his administration sets crypto policy.","cbs"),
"environment":s(20,16,"high","He left the Paris Agreement, moved to end the federal finding that greenhouse gases endanger health, and signed a law that cut clean energy support. The permitting law could help power lines get built.","wtrump","sen25","bpc"),
"nextgen":s(28,32,"medium","The 2025 law adds about $3.3 trillion to the debt and CBO expected 11.8 million more uninsured. He proposed housing steps, then declined to sign the bipartisan housing law, which took effect anyway.","house25","wroad","hw"),
"middle":s(40,44,"medium","CBO put middle-income households $800 to $1,200 a year ahead from the 2025 law. Tariffs take back about $820 of that in 2026.","dist","tf"),
"honesty":s(8,16,"high","He said there is \"no inflation\" when it was 3.7%, and that a rate cut would create a surplus, which the numbers rule out. Fact checkers have documented many such claims.","factcheck"),
"freedom":s(26,30,"medium","The Supreme Court ruled that he lacked power to impose emergency tariffs and struck down his birthright citizenship order. Both skipped a vote in Congress. He won other cases on control of agencies.","ncc"),
"education":s(50,46,"medium","Students can now use Pell Grants for short job training. His goal of one million apprentices had no published plan as of a December 2025 report.","pell","wm"),
"fairness":s(18,22,"high","CBO found the poorest tenth of households lose about $1,200 a year under the 2025 law while the top tenth gain about $13,600.","dist")},
"money_facts":["About $2.2 billion of income listed for 2025, including about $1.4 billion tied to crypto.","Court judgments listed as liabilities, including two owed to E. Jean Carroll. The money judgment in his New York civil fraud case was thrown out in 2025.","The White House says there are no conflicts of interest."],
"money_view":"The income is disclosed, so its origin is visible. The problem is the overlap: he profits from an industry that his appointees regulate. The sources I read do not show theft, bribery or insider trading.",
"policies":[
pol("Higher tariffs on 14 trading partners","New import taxes of 15% to 35% on economies accused of overproducing, expected around February 2027.","About $130 per household in 2027, or nearly $1,100 counting all current tariffs. The new ones raise about $227 billion over ten years.","American importers pay at the border. Much of that reaches shoppers and businesses as higher prices.","Tariffs can protect specific factories. They have a weak record of shrinking the overall trade gap, because that depends more on saving and borrowing.",["t301","t301w"],"tf301","ap"),
pol("A three-point cut in interest rates","He wants the Federal Reserve to cut its rate from about 4% to about 1%.","I don't know. I found no neutral estimate of the full effect.","Savers earn less, and everyone pays if inflation speeds up. Borrowers gain at first.","Interest was about $1.1 trillion of a deficit near $2 trillion, so even free borrowing would not produce the surplus he describes. The Fed raised rates in December.",["rate"],"factcheck","fx")]})
P.append({"id":"vance","name":"JD Vance","party":"R","office":"Vice President","group":"executive","term":"Since January 20, 2025",
"line":"Leads a worthwhile fight against fraud with numbers nobody can check. His record is mostly the administration's record.",
"best":"He took on a real problem, waste in federal benefits, and his wealth has a visible source.",
"worst":"He calls disputed figures \"fraud\", and he cast the deciding vote for a law that adds about $3.3 trillion to the debt.",
"scores":{
"money":s(26,30,"medium","He broke the tie for the 2025 law, which CBO said would add about $3.3 trillion to deficits, and he backs the administration's tariffs. Cutting improper payments would help if the savings are real.","sen25","gaofraud"),
"safety":s(50,70,"low","He supports the same enforcement push as the president. I found little that is separately his.","wvance","asher"),
"finances":s(72,58,"medium","He listed $7.2 million to $26.9 million in assets and $1.25 million to $5.5 million in debts. Book income jumped while he has been in office.","vfin"),
"environment":s(24,20,"medium","His tie-breaking vote passed a law that rolled back billions in clean energy credits.","sen25"),
"nextgen":s(34,38,"medium","The same law cut Medicaid. He would argue that lower taxes and less fraud leave families better off.","sen25","rand"),
"middle":s(40,44,"medium","Middle-income households gained from the tax law and lost to tariffs.","dist","tf"),
"honesty":s(36,40,"medium","He said his task force found $230 billion of fraud. The total also counts waste and payment errors, and the method is unpublished. He reportedly opposed starting the Iran war in private and defended it in public, which is normal for a vice president but still a gap.","gaofraud","wvance"),
"freedom":s(34,38,"low","He said an immigration officer who killed a U.S. citizen had absolute immunity, which legal experts disputed.","wvance"),
"education":s(46,42,"low","The law he helped pass created job-training Pell Grants. I found no education program of his own.","pell","sen25"),
"fairness":s(26,30,"medium","The 2025 law moves income from the poorest tenth to the top tenth, by CBO's figures.","dist")},
"money_facts":["Assets of $7.2 million to $26.9 million before debts, mostly index funds and cash.","Royalties from Hillbilly Elegy of $1 million to $5 million in 2025, up from $50,000 to $100,000 in 2024.","A Schwab credit line and a home mortgage are the listed debts."],
"money_view":"His wealth comes from a bestselling book and venture capital, both visible. The jump in royalties while in office deserves watching. The sources I read do not show theft, bribery or insider trading.",
"policies":[
pol("Task force to eliminate fraud","A White House group he chairs that looks for fraud across federal benefit programs.","I don't know. I found no published budget for it.","Taxpayers fund it and gain if the savings are real. Some honest applicants will face slower approvals.","Improper payments are a real problem, about $186 billion in fiscal 2025. Past efforts moved the number slowly, and this one has not published its method.",["fraud","fraudv"],"gaofraud","rci")]})
P.append({"id":"johnson","name":"Mike Johnson","party":"R","office":"Speaker of the House","group":"congress","term":"Speaker until January 3, 2027, when the new House meets",
"line":"Passed a huge law with a tiny majority, at a high cost to the debt. Gave ground to the president on oversight.",
"best":"He held a razor-thin majority together, helped pass the housing and permitting laws, and has very modest personal wealth.",
"worst":"He oversaw a 43-day shutdown and reversed himself on releasing the Epstein files.",
"scores":{
"money":s(26,30,"high","He steered the 2025 law through the House. CBO put its cost at about $3.3 trillion over ten years, even after large spending cuts.","house25"),
"safety":s(50,66,"low","He passed the Laken Riley Act and large increases in border enforcement money. The link to falling crime is unproven.","azf","asher","house25"),
"finances":s(76,80,"medium","Forbes estimated his net worth at $350,000, with a home, a small pension and savings and no other declared assets.","forbes"),
"environment":s(24,24,"medium","The 2025 law cut clean energy funding, and in 2017 he questioned whether people cause climate change.","house25","wjohnson"),
"nextgen":s(38,42,"medium","He passed the bipartisan housing law. He also passed Medicaid cuts that CBO linked to millions losing coverage.","wroad","house25"),
"middle":s(42,46,"medium","Tax relief on tips and overtime helped many workers. The gains for middle earners were small beside those at the top.","house25","dist"),
"honesty":s(34,38,"medium","He called for full release of the Epstein files, then changed position within a week after the president objected. In 2020 he said election claims had \"a lot of merit\" and later said he had never supported claims of massive fraud. He calls this Congress one of the most productive ever, while a Pew analysis found it among the least productive in 40 years.","wjohnson","pbsmj","azf"),
"freedom":s(40,40,"medium","He has a long record defending religious liberty in court. He also delayed swearing in an elected member for weeks and sent the House home to avoid votes.","wjohnson"),
"education":s(52,50,"low","The 2025 law opened Pell Grants to short job training.","pell"),
"fairness":s(28,32,"high","By CBO's figures, the law he championed takes from the poorest tenth and gives most to the top tenth.","dist")},
"money_facts":["Forbes estimated net worth at about $350,000 in October 2025.","A Shreveport home worth about $600,000 before debt, plus a modest pension and savings account.","No other assets declared."],
"money_view":"Among the cleanest pictures in this group. The unknown is his mortgage and debt, which the source does not size. Nothing I read suggests theft, bribery or insider trading.",
"policies":[
pol("The 2025 tax and spending law","Extends the 2017 tax cuts, adds breaks for tips and overtime, and cuts Medicaid, food aid and clean energy.","About $3.3 trillion added to deficits over ten years, by CBO's estimate.","Future taxpayers through debt, and lower-income households through smaller benefits.","Supporters expected growth to shrink deficits. Fiscal 2026 went the other way, up 12% to about $2.0 trillion.",["def27"],"house25","cbo","dist"),
pol("Work rules for Medicaid","Adults covered by the Medicaid expansion must show work or similar activity from January 1, 2027. About 31 states are holding off penalties until mid-2027.","It saves federal money. CBO ties about 5.3 million more uninsured people in 2034 to these rules.","People who lose coverage, states that must run the checks, and hospitals that treat the uninsured.","I expect enrollment to fall. I doubt it will raise employment much, because paperwork tends to remove eligible people too.",["medenr","medwork"],"medicaid","rand")]})
P.append({"id":"thune","name":"John Thune","party":"R","office":"Senate Majority Leader","group":"congress","term":"Becomes Minority Leader when the new Senate convenes on January 3, 2027",
"line":"The steadiest of the Republican leaders here. Resisted pressure to end the filibuster and produced two bipartisan laws, while backing costly tax cuts.",
"best":"He kept the 60-vote rule under heavy pressure from his own president and moved permitting and housing laws with votes from both parties.",
"worst":"He once warned about tariffs, then urged colleagues to keep them, and he led passage of a $3.3 trillion law.",
"scores":{
"money":s(32,38,"medium","He led Senate passage of the 2025 law. Faster permitting could lower some energy costs over time.","sen25","thunep"),
"safety":s(50,62,"low","The law he passed added about $350 billion for border and security. I found little specific to local crime.","sen25","asher"),
"finances":s(76,78,"medium","Forbes estimated his net worth at $3 million, made up of a home, a pension and savings.","forbes"),
"environment":s(38,38,"medium","He passed the rollback of clean energy credits. The permitting law helps power lines and geothermal but narrows environmental review.","sen25","bpc"),
"nextgen":s(42,46,"medium","The housing law is a real step. The Medicaid cuts and added debt pull the other way.","thuneb","sen25","rand"),
"middle":s(44,48,"medium","Middle earners gained modestly from the tax law. The permitting law requires data centers to carry their own power costs.","dist","thunep"),
"honesty":s(62,62,"medium","He told his party plainly that the votes to change the filibuster were not there. His shift on tariffs since 2018 is the main mark against him.","time","rollcall","newsmax","wthune"),
"freedom":s(56,60,"medium","Keeping the 60-vote rule forces broad agreement before big national changes. He opposed a vote to end emergency tariffs on Canada, which left that power with one person.","time","newsmax"),
"education":s(52,50,"low","He helped pass job-training Pell Grants. I found little else of his in this area.","pell","sen25"),
"fairness":s(30,34,"high","The 2025 law's gains go mostly to the top tenth of households.","dist")},
"money_facts":["Forbes estimated net worth at about $3 million in October 2025.","A South Dakota home valued under $600,000, a pension and a government savings account."],
"money_view":"An ordinary picture for someone with a long Senate career. Nothing I read suggests theft, bribery or insider trading.",
"policies":[
pol("Faster permits for energy and building projects","A law signed in December 2026 that sets deadlines for federal reviews and limits lawsuits.","I don't know the total. It authorizes $300 million a year for historic preservation and $20 million a year for local permitting.","Mostly developers and utility customers. Communities and environmental groups lose some power to delay projects.","Permitting delays are real, so this should speed construction. The White House claims large savings per person, which I would not count on. Power demand is rising quickly.",["elec"],"bpc","hpac","thunep"),
pol("Limits on big investors buying houses","The 2026 housing law stops investors that own 350 or more houses from buying most others, and aims to expand supply.","I don't know. I did not find a cost estimate.","Large investors lose a market. Some renters may see fewer houses offered for rent.","Investor limits help some local buyers. Lower prices nationally depend on building more homes, and high interest rates slow that.",["starts"],"hw","wroad")]})
P.append({"id":"schumer","name":"Chuck Schumer","party":"D","office":"Senate Minority Leader","group":"congress","term":"Becomes Majority Leader in January 2027 and retires when his term ends in 2029",
"line":"A long record on climate and industry, and an agenda that does not say how it will be paid for.",
"best":"He passed major climate, infrastructure and gun safety laws when he last led the Senate.",
"worst":"His party's early agenda could add about $4.1 trillion to deficits, and he has not explained the funding.",
"scores":{
"money":s(34,36,"medium","Ending tariffs would lower some prices. The wider agenda could add about $4.1 trillion to deficits without offsets, which pushes the other way.","crfb","pbss"),
"safety":s(54,52,"low","He passed the Bipartisan Safer Communities Act as majority leader. Crime is not among the priorities he listed for 2027.","wschumer","pbss"),
"finances":s(66,58,"medium","Forbes estimated his net worth at $7 million, mostly a home and savings. Close relatives work in lobbying for Blackstone and OpenAI, which creates an appearance of conflict.","forbes","wschumer"),
"environment":s(70,70,"medium","He steered the Inflation Reduction Act through the Senate, a major climate law.","wschumer"),
"nextgen":s(62,60,"medium","He wants health subsidies restored and children's coverage expanded. Leaving the bill unpaid shifts the cost to the same young people.","pbss","crfb"),
"middle":s(60,58,"medium","Lower tariffs and health premiums would help middle earners. A higher minimum wage lifts pay for some and costs others their jobs.","tf301","cbowage"),
"honesty":s(52,50,"medium","He leads with a stock trading ban after blocking a version in September. He gave reasons at the time: a voter ID rule was attached and the bill skipped the executive branch.","cbsstock","pbss"),
"freedom":s(56,52,"low","He opposed tariffs imposed without Congress. He has not said whether he would weaken the 60-vote rule.","pbss","cfr"),
"education":s(58,58,"low","The CHIPS and Science Act he passed supports industrial jobs. His 2027 list has little on schools or training.","wschumer","pbss"),
"fairness":s(66,62,"medium","Health credits and wages aim help at lower earners. More than $50 billion of the subsidy cost would likely go to better-off households.","crfbaca","cbowage")},
"money_facts":["Forbes estimated net worth at about $7 million in October 2025, including a Brooklyn condo worth about $3 million.","A daughter has lobbied for OpenAI since September 2026, and a son-in-law works in government relations at Blackstone."],
"money_view":"His own finances look ordinary after decades in office. The family lobbying ties are legal and public, but he will be writing rules for AI and finance. Nothing I read suggests theft, bribery or insider trading.",
"policies":[
pol("Bring back larger health insurance credits","Restores the bigger subsidies for people who buy their own insurance.","About $405 billion through 2037, by one estimate. CBO's earlier figure was $350 billion over ten years.","Federal taxpayers, through borrowing unless Congress finds offsets.","CBO expected 3.8 million more people insured, so I am confident it raises coverage. Getting 60 Senate votes and the president's signature is the hard part.",["aca","acaw"],"crfb","becker","crfbaca"),
pol("Repeal the tariff increases","Ends the tariffs imposed since 2025.","About $1.8 trillion in lost federal revenue through 2037.","The Treasury, and so future taxpayers. Shoppers and importers gain.","Prices on imported goods should ease. A veto is close to certain, and an override needs two-thirds of both chambers.",["tarrep"],"crfb","tf301"),
pol("Ban stock trading by top officials","Stops lawmakers and senior officials from trading individual stocks.","I found no estimate. The cost to taxpayers should be small.","The officials themselves.","It removes a real conflict, and both parties say they want it. They disagree over whether officials must sell what they already own.",["stockban"],"stock","cbsstock","pbss")]})
P.append({"id":"jeffries","name":"Hakeem Jeffries","party":"D","office":"House Minority Leader","group":"congress","term":"Speaker-designate. The House votes on January 3, 2027",
"line":"Offers a clear plan aimed at household costs, with prices missing. Hurt by answering gerrymandering with gerrymandering.",
"best":"He helped write the bipartisan First Step Act, and he spells out what he plans to do and when.",
"worst":"The first phase of the plan could add about $4.1 trillion to deficits, and he pushed Democratic states to redraw maps for advantage.",
"scores":{
"money":s(34,36,"medium","Same trade as Schumer: ending tariffs lowers some prices, while about $4.1 trillion of unfunded plans pushes borrowing up.","crfb","pbsj"),
"safety":s(58,54,"low","He was a key sponsor of the First Step Act, a bipartisan sentencing reform. His new agenda mentions violence prevention without detail.","wjeffries","pbsj"),
"finances":s(70,60,"medium","Forbes estimated his net worth at $2 million, mostly his apartment. He relies heavily on finance and real estate donors, which is legal and common.","forbes","wjeffries"),
"environment":s(58,52,"low","He opposed the 2025 clean energy cuts. He has not endorsed the Green New Deal, and he backed pausing New York's congestion charge.","house25","wjeffries"),
"nextgen":s(62,56,"medium","He would reverse Medicaid and food aid cuts and expand children's coverage. The plan leaves the bill to future taxpayers.","pbsj","crfb"),
"middle":s(60,56,"medium","The child tax credit, wages and health costs are all on his list. None has a price or a way to pay attached yet.","pbsj"),
"honesty":s(54,52,"medium","He said openly that he no longer supports Medicare for All after years of sponsoring it. His agenda leaves out its cost.","wjeffries","pbsj"),
"freedom":s(56,42,"medium","He backs voting rights law and an end to emergency-style budget cuts. He also led a drive to redraw congressional maps for party gain, which weakens voters' choice. Republican states did the same first.","pbsj","wjeffries"),
"education":s(50,46,"low","The agenda I read says little about schools, training or entry-level jobs. CBO expects a $17 minimum wage to cut some low-wage jobs.","pbsj","cbowage"),
"fairness":s(64,60,"medium","Most of his agenda is aimed at lower earners, by restoring food aid and Medicaid and raising the wage floor.","pbsj","crfb")},
"money_facts":["Forbes estimated net worth at about $2 million in October 2025. His apartment is the largest asset.","About $1.1 million in 2019 and 2020 campaign money came from finance, real estate and insurance."],
"money_view":"His personal wealth has a clear source. The donor mix is the thing to watch when his House writes finance and housing bills. Nothing I read suggests theft, bribery or insider trading.",
"policies":[
pol("Raise the federal minimum wage","The first increase since 2009. No figure has been named, so I use CBO's study of a $17 wage.","About $46 billion added to deficits over ten years, in CBO's 2023 study.","Employers and their customers, plus workers whose jobs disappear.","CBO expected raises for 8.9 million workers, 400,000 fewer people in poverty, and about 700,000 fewer jobs. A smaller increase would soften both effects.",["wage"],"cbowage","pbsj"),
pol("Undo the Medicaid and food aid cuts","Reverses the health and SNAP parts of the 2025 law.","About $1.6 trillion for health and $250 billion for food aid through 2037.","Federal taxpayers, through borrowing unless other taxes rise.","It would restore coverage. The president signed those cuts, so I see almost no path to his signature on a full reversal.",["undo"],"crfb","pbsj"),
pol("Cap insulin at $35 a month","A price cap for patients. The report I read does not spell out who is covered.","I don't know. I found no current estimate.","Insurers first, then everyone who pays premiums, by a small amount.","It is simple and popular, so it is one of the likelier items here to become law.",["insulin"],"pbsj")]})
P.append({"id":"jordan","name":"Jim Jordan","party":"R","office":"House Judiciary Chair","group":"congress","term":"Becomes House Minority Leader in January 2027",
"line":"Consistent about smaller government in words. His vote for the 2025 law cuts against his balanced-budget message.",
"best":"He is open about what he believes, has modest finances, and has pressed agencies on surveillance and speech.",
"worst":"He campaigns on a balanced budget and voted for a law that adds about $3.3 trillion to deficits.",
"scores":{
"money":s(40,34,"medium","He calls for spending cuts and a balanced budget. He supported the 2025 law, which CBO said adds about $3.3 trillion to deficits.","epoch","house25"),
"safety":s(50,58,"low","He has pushed immigration enforcement as Judiciary chair. I found no clear link to local crime results.","epoch","asher"),
"finances":s(78,80,"medium","His filing lists $258,000 to $845,000 in assets, not counting homes, and no debts.","jfin","cap"),
"environment":s(18,18,"medium","He voted to stop the EPA from regulating greenhouse gases and against renewable energy credits.","wjordan"),
"nextgen":s(32,32,"medium","He opposed the Affordable Care Act and backed the Medicaid cuts. He favors choice and price competition in health care.","epoch","breit"),
"middle":s(38,38,"low","He relies on lower taxes and less regulation to lift pay. Middle earners gained modestly from the 2025 law.","breit","dist"),
"honesty":s(38,42,"medium","He has disputed the 2020 election result. He reversed himself on requiring warrants for surveillance after voting for them in 2024.","epoch"),
"freedom":s(50,42,"medium","He investigated government pressure on speech, a real concern. His committee also sent subpoenas and legal threats to researchers and student interns, which can chill speech.","wjordan"),
"education":s(48,44,"low","He supports school choice and voted for the law that created job-training grants.","breit","pell"),
"fairness":s(26,28,"medium","He backed a law whose gains go mostly to the top tenth, and he wants stricter work rules for aid.","dist","breit")},
"money_facts":["Assets of $258,000 to $845,000, not counting homes, in his 2025 filing.","No debts listed.","One stock trade disclosed since January 2025, and he voted for the July 2026 bill to restrict trading."],
"money_view":"Modest for someone in Congress since 2007. Some websites claim he is worth $30 million, which his filing does not support. Nothing I read suggests theft, bribery or insider trading.",
"policies":[
pol("Balance the budget with tax and spending cuts","Lower taxes, less regulation and lower federal spending.","I don't know. I found no detailed plan to price.","People who use federal programs, if spending falls enough to cover the tax cuts.","The deficit is about $2.0 trillion. Cutting taxes first makes balance harder, and he will lead a minority without control of the floor.",["balance","veto"],"pbsjj","breit","epoch","cbo")]})
# (id, person, statement, percent, due, how settled, conditional)
PR=[
("speaker","jeffries","Hakeem Jeffries is elected Speaker by January 7, 2027.",96,"2027-01-07","House roll call","happens"),
("sita","johnson","The Stop Insider Trading Act becomes law before this Congress ends.",4,"2027-01-03","Congress.gov","happens"),
("t301","trump","The new Section 301 rates are in force on at least five of the 14 economies.",75,"2027-06-30","U.S. Trade Representative notices","happens"),
("t301w","trump","The U.S. goods trade deficit for 2027 is at least 5% smaller than for 2026.",30,"2028-02-28","Census Bureau annual trade figures","works"),
("rate","trump","The Fed's rate is at least one full point lower than it was on December 24, 2026.",8,"2027-12-31","Federal Reserve","happens"),
("fraud","vance","The government's improper payment total for fiscal 2026 is below the $186 billion of fiscal 2025.",40,"2027-06-30","Government Accountability Office","works"),
("fraudv","vance","A federal watchdog or CBO confirms at least $50 billion of savings from the task force.",5,"2027-12-31","GAO, inspector general or CBO report","works"),
("def27","johnson","The federal deficit for fiscal 2027 is smaller than for fiscal 2026.",35,"2027-10-31","Congressional Budget Office","works"),
("medenr","johnson","Medicaid enrollment in December 2027 is at least one million below December 2026.",75,"2028-04-30","Federal Medicaid enrollment data","happens"),
("medwork","johnson","A CBO, GAO or peer-reviewed study finds the work rules raised employment.",12,"2028-12-31","The published study","works"),
("elec","thune","Home electricity prices rise more slowly than overall inflation from December 2026 to December 2028.",35,"2029-01-31","Bureau of Labor Statistics","works"),
("starts","thune","More homes are started in 2027 than in 2026.",45,"2028-01-31","Census Bureau housing starts","works"),
("aca","schumer","Larger health insurance credits become law.",20,"2027-12-31","Congress.gov","happens"),
("acaw","schumer","If the credits become law, marketplace enrollment rises at the next sign-up period.",88,"2028-03-31","Federal enrollment report","if"),
("tarrep","schumer","A law repealing most of the tariffs added since 2025 takes effect.",4,"2027-12-31","Congress.gov","happens"),
("stockban","schumer","A law limiting stock trading by members of Congress takes effect or is signed.",35,"2027-12-31","Congress.gov","happens"),
("wage","jeffries","A higher federal minimum wage is signed into law.",8,"2027-12-31","Congress.gov","happens"),
("undo","jeffries","A full reversal of the 2025 Medicaid cuts becomes law.",2,"2027-12-31","Congress.gov","happens"),
("insulin","jeffries","A $35 insulin cap for people with private insurance becomes law.",20,"2027-12-31","Congress.gov","happens"),
("balance","jordan","The federal budget is balanced in any year through fiscal 2030.",1,"2030-10-31","Congressional Budget Office","works"),
("veto","jordan","Congress does not override any presidential veto during 2027.",80,"2027-12-31","Senate veto records","happens"),
("cpi",None,"Consumer prices rise less than 3.0% in the year to December 2027.",45,"2028-01-31","Bureau of Labor Statistics","country"),
("jobs",None,"Unemployment is above 4.5% in December 2027.",40,"2028-01-31","Bureau of Labor Statistics","country"),
("murder",None,"The FBI reports fewer murders for 2026 than for 2025.",95,"2027-10-31","FBI annual crime report","country"),
("shut",None,"Federal funding lapses after the March 19, 2027 deadline, by April 1.",25,"2027-04-01","Office of Management and Budget","country"),
]
PR+=world.PR
SRC.update(world.SRC)
P+=world.people(s,pol)
COURT=[("Trump v. Slaughter","A president may fire members of independent agencies such as the FTC.","6 to 3, opinion by Roberts"),
("Trump v. Cook","A Federal Reserve governor keeps the job while a lawsuit over the firing goes on.","5 to 4, opinion by Roberts"),
("Learning Resources v. Trump","The emergency powers law does not let a president impose tariffs.","Opinion by Roberts"),
("Trump v. Barbara","The order ending birthright citizenship for some children is struck down.","Opinion by Roberts"),
("Louisiana v. Callais","States have less room to use race when drawing election districts.","Opinion by Alito, dissent by Kagan"),
("West Virginia v. B.P.J.","States may bar transgender girls from girls' school sports.","Divided court"),
("United States v. Hemani","A person cannot be prosecuted just for having both a gun and a controlled substance.","Unanimous")]
RACES=[("KY","Kentucky","Andy Beshear (D) is term-limited",["Rocky Adkins (D)","Jacqueline Coleman (D)","James Comer (R)","Rick Hardin (R)","Charles Martin (R)","Brett St. Amand (R)","Geary Cooney Jr. (I)","Jonathan Hay (I)","Katie Dapkus (Kentucky Party)"],"Leans Republican"),
("LA","Louisiana","Jeff Landry (R) has not said whether he will run",["Gary Crockett (D)","Dustin Granger (D)"],"Leans Republican"),
("MS","Mississippi","Tate Reeves (R) is term-limited",["Chuck Espy (D)","Ivana Williams (D)","Priscilla Williams-Till (D)","Lynn Fitch (R)","Andy Gipson (R)","Philip Gunn (R)","Shad White (R)"],"Leans Republican")]
# Fill these in at each update. OPENED holds the opening date of any prediction added after the first set.
OPENED={}
SETTLED={}   # id: True (it happened), False (it did not), None (void, its condition was never met)
# checks
pid={p[0] for p in PR}; seen=set()
for p in P:
    assert list(p["scores"])==[c[0] for c in CRIT],p["id"]
    t=0
    for k,v in p["scores"].items():
        assert (v["a"]+v["b"])%2==0,(p["id"],k); v["score"]=(v["a"]+v["b"])//2; t+=v["score"]
        for x in v["src"]: assert x in SRC,x; seen.add(x)
    p["overall"]=int(t/10+.5)
    for q in p["policies"]:
        for x in q["preds"]: assert x in pid,x
        for x in q["src"]: assert x in SRC,x; seen.add(x)
    print(p["name"],p["overall"],[v["score"] for v in p["scores"].values()])
print("unused sources",set(SRC)-seen)
import os
D={"updated":UPDATED,"criteria":[dict(zip(("id","name","about","a","b"),c)) for c in CRIT],"people":P,"world":{"ind":{k:dict(zip(("infl","cpi","cpirank","press","pressrank","free","clim","climrank","hom","homyear"),v)) for k,v in world.IND.items()},"new":world.NEW},
"predictions":[dict(zip(("id","who","text","p","due","settle","kind"),x),opened=OPENED.get(x[0],"2026-12-24"),status=("open" if x[0] not in SETTLED else "void" if SETTLED[x[0]] is None else "settled"),result=SETTLED.get(x[0])) for x in PR],
"sources":{k:dict(zip(("name","url","trust","lean","view"),v)) for k,v in SRC.items()},
"cabinet":json.load(open("rosters/_cab.json"))[1:],"court":json.load(open("rosters/_court.json"))+[{"name":"Ketanji Brown Jackson","by":"Joe Biden","party":"D","vote":"53–47","since":"2022"}],
"rulings":[dict(zip(("case","held","vote"),c)) for c in COURT],"races":[dict(zip(("abbr","state","now","candidates","rating"),r)) for r in RACES]}
json.dump(D,open(OUT+"/site.json","w"),ensure_ascii=False,indent=1)
