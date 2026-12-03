# The Quiet Money, episode 2: "Why Your Tax Rate Is Higher Than a Billionaire's" (long-form, ~9 min).
# Facts: ProPublica "The Secret IRS Files" (2021); Warren Buffett, NYT "Stop Coddling the Super-Rich" (Aug 2011);
# White House CEA study (Sep 2021): 400 wealthiest families, avg 8.2% federal individual income tax rate 2010-2018
# incl. unrealized gains; 2025 US brackets (10-37%), long-term gains 0/15/20% + 3.8% NIIT, payroll 7.65%,
# Social Security wage base $176,100 (2025). $100k example: single filer, 2025 standard deduction $15,000.
SCENES_MODULE = "finance_scenes2"
AMBIENT = "finance"
CAPTIONS = False
XFADE = 0.3
FADE = 0.001
GAP, TAIL = 0.3, 0.5
KOKORO_VOICE = "am_adam"
FINAL = "x264"
MUSIC_SEED = 2
PRON = {"401(k)": "four-oh-one-k", "IRS": "I R S", "ProPublica": "Pro Publica", "CEO": "C E O",
        "$176,100": "a hundred seventy-six thousand dollars", "$100,000": "a hundred thousand dollars",
        "7.65%": "seven point six five percent", "8.2%": "eight point two percent", "3.8%": "three point eight percent",
        "%": " percent"}

LONG = [
    # ---------- cold open ----------
    dict(scene="buffett", text=[
        "In 2011, one of the richest men in the world wrote something strange in the New York Times.",
        "Warren Buffett said his secretary paid a higher tax rate than he did.",
        "He paid about seventeen percent of his taxable income. The people in his office? About thirty-six percent on average.",
    ]),
    dict(scene="rate_bars", text=[
        "And he's not an exception. Leaked IRS data later showed the twenty-five richest Americans paid a true tax rate of just three point four percent.",
        "The typical American household? Around fourteen percent.",
    ]),
    dict(scene="question", text=[
        "So how is that possible? How does someone worth billions end up with a lower rate than a nurse, or a teacher, or you?",
        "The answer isn't secret offshore accounts or some shady trick. It's mostly in plain sight, in the tax code itself.",
        "It's not one trick. It's four rules, and they all point in the same direction.",
    ]),
    dict(scene="title2", text=["Let's go through them one by one. And at the end, what you can actually do about it."]),
    # ---------- chapter 1 ----------
    dict(scene="two_money", args=dict(chap="1 · Income vs. wealth"), text=[
        "Rule number one. The tax system mostly taxes income, not wealth.",
        "Income is money you earn. Wages, salary, tips, a bonus.",
        "Wealth is what you own. Shares, companies, buildings, land.",
    ]),
    dict(scene="stock_grow", text=[
        "When your salary goes up, you pay more tax that same year.",
        "But when a billionaire's shares go up by ten billion dollars, the tax bill on that growth is zero.",
        "As long as they don't sell, that growth is unrealized. And unrealized gains are simply not taxed.",
        "For the richest people, most of their money arrives exactly this way. Quietly, untaxed.",
    ]),
    dict(scene="salary_vs_stock", text=[
        "That's why so many founders take tiny salaries. For years, Jeff Bezos was paid about eighty-one thousand dollars a year at Amazon. His real pay was the stock.",
        "A salary is the most heavily taxed money there is. So the rich take as little of it as they can.",
    ]),
    # ---------- chapter 2 ----------
    dict(scene="ladder", args=dict(chap="2 · Two tax ladders"), text=[
        "Rule number two. Even when the rich do sell, they climb a different ladder.",
        "Wages in the US are taxed on a ladder that goes from ten percent all the way up to thirty-seven percent.",
        "But profits from investments held for more than a year use a much shorter ladder. Zero, fifteen, or twenty percent.",
        "Add a three point eight percent investment tax at the top, and the highest rate is still under twenty-four percent.",
    ]),
    dict(scene="same100k", text=[
        "Let's make it concrete. Imagine two people who each make a hundred thousand dollars this year.",
        "The first one earns it as a salary. After income tax and payroll tax, the federal bill is roughly twenty-one thousand dollars.",
        "The second one earns it by selling stocks they held for years. Their bill? Roughly five and a half thousand.",
        "Same amount of money. Almost four times less tax. Just because of where the money came from.",
    ]),
    dict(scene="paycheck", text=[
        "Think about what that means for a normal job. A nurse, a teacher, an electrician.",
        "Every hour they work is taxed on the steep ladder, and it's taken out automatically, before the money even reaches their account.",
        "There's no waiting, no choosing when to sell, no planning around it. The tax is simply gone.",
        "The investor, on the other hand, decides when, and if, they ever pay at all.",
    ]),
    dict(scene="dividends", text=[
        "And it's not just selling shares. Most dividends, the cash companies pay to their owners, get the same low rates.",
        "So the more of your money comes from owning things, the lower your tax rate tends to be.",
    ]),
    # ---------- chapter 3 ----------
    dict(scene="payroll", args=dict(chap="3 · The payroll tax"), text=[
        "Rule number three is the one most people forget about. The payroll tax.",
        "Before income tax even starts, seven point six five percent of every paycheck goes to Social Security and Medicare.",
        "Your employer pays the same amount again on top. Economists argue a lot of that really comes out of your wages too.",
        "Investment income pays none of it. Not a cent.",
        "So a salary gets taxed twice in a way: once by the payroll tax, and again by income tax. Investment gains skip the first one completely.",
    ]),
    dict(scene="sscap", text=[
        "And there's a twist. The Social Security part, six point two percent, only applies up to a cap. In 2025, that cap was about $176,100.",
        "A nurse making eighty thousand pays it on every single dollar.",
        "A CEO making ten million pays it on the first hundred seventy-six thousand, and nothing on the rest. That's under two percent of their pay.",
        "So the bigger the salary, the smaller this tax becomes as a share of it.",
    ]),
    # ---------- chapter 4 ----------
    dict(scene="carried", args=dict(chap="4 · Carried interest"), text=[
        "Rule number four is famous among people who manage money. It's called carried interest.",
        "Private equity and hedge fund managers usually get paid a share of the profits they make for investors. Often twenty percent.",
        "That's their pay for doing their job. It looks a lot like a salary.",
        "But under current rules, much of it can be taxed as investment gains, at twenty percent instead of thirty-seven.",
        "Politicians from both parties have promised to close it. It's still there.",
    ]),
    # ---------- chapter 5 ----------
    dict(scene="four_hundred", args=dict(chap="5 · Adding it all up"), text=[
        "So what happens when you stack all four rules together?",
        "In 2021, economists at the White House estimated the tax rate of the four hundred richest families in America, counting the growth of their wealth.",
        "Their average federal income tax rate came out to just 8.2%.",
        "That's lower than a lot of middle-class families pay on their paychecks alone.",
    ]),
    dict(scene="zero_list", text=[
        "And in some years, the bill doesn't just get small. It disappears.",
        "According to the leaked IRS records, Elon Musk paid zero federal income tax in 2018. Jeff Bezos paid zero in 2007 and again in 2011.",
        "Michael Bloomberg, Carl Icahn and George Soros all had years with no federal income tax at all.",
        "Not because they did anything illegal, but because on paper, their taxable income was tiny compared to their wealth.",
    ]),
    dict(scene="cycle", text=[
        "And remember, the rich can also borrow against their shares instead of selling, and pass them on at death with the gains wiped out.",
        "We broke that whole playbook down in our video Buy, Borrow, Die. It's linked in the description.",
        "Put it all together, and you get a system where the people with the most money often pay the lowest rate.",
    ]),
    dict(scene="legal2", text=[
        "Is any of this illegal? No. Every rule here is written into the tax code.",
        "Whether it's fair is a different question. And that's one you get to decide.",
    ]),
    # ---------- chapter 6 ----------
    dict(scene="takeaways", args=dict(chap="6 · What you can do", n=0), text=[
        "So what can a normal person actually do with this? Here's the honest part.",
        "Lesson one. Your salary is the most heavily taxed money you'll ever have. Every raise is great, but it's taxed at the top of your ladder.",
    ]),
    dict(scene="takeaways", args=dict(n=1), text=[
        "Lesson two. Start owning things, even small amounts. And when you invest, try to hold for more than a year, so any profit gets the lower long-term rates.",
    ]),
    dict(scene="takeaways", args=dict(n=2), text=[
        "Lesson three. Use the accounts built for regular people. A 401(k), a traditional IRA or a Roth IRA let your investments grow without yearly tax.",
        "If your employer matches your contributions, that's free money. Take it.",
        "Those accounts are the closest thing regular people get to the untaxed growth the rich enjoy.",
    ]),
    dict(scene="takeaways", args=dict(n=3), text=[
        "And lesson four, the one almost nobody knows. If your total taxable income is low enough, long-term investment gains can be taxed at zero percent.",
        "For example, in 2025 a single person with under about forty-eight thousand dollars of taxable income could pay zero on long-term gains.",
        "Billionaires have their loopholes. That one is yours.",
    ]),
    dict(scene="outro", text=[
        "The rich don't follow different laws. They just earn their money in the forms the law treats best.",
        "So tell me in the comments. Should investment income be taxed like a salary? I read every one.",
        "Subscribe to The Quiet Money for the next part of the playbook.",
        "This video is for education only, and not financial advice.",
    ]),
]
SHORT = []
for _s in LONG:
    if _s.get("args", {}).get("chap"):
        _s["chapter"] = _s["args"]["chap"].split("· ")[-1]


def _i(name, k=0):
    return [i for i, sg in enumerate(LONG) if sg["scene"] == name][k]


SFX = [(_i("buffett"), "hit", 0.3), (_i("rate_bars"), "pop", 4.0), (_i("title2"), "riser", 0.0), (_i("title2"), "hit", 1.0),
       (_i("stock_grow"), "ching", 6.0), (_i("ladder"), "pop", 2.0), (_i("same100k"), "ching", 9.0),
       (_i("payroll"), "hit", 6.0), (_i("sscap"), "pop", 3.0), (_i("carried"), "ching", 4.0),
       (_i("four_hundred"), "hit", 8.0), (_i("legal2"), "hit", 0.6), (_i("outro"), "pop", 3.0)]


def thumb(S, c):
    S.thumbnail2(c)
