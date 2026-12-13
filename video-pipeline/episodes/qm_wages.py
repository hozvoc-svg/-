# The Quiet Money, episode 5: "Why Your Salary Is Taxed More Than a Billionaire's Fortune" (motion-graphics, variant: teal/orange, blinds, grid floor).
# Facts (federal, 2025): ordinary brackets 10–37%; long-term capital gains 0/15/20% (+3.8% NIIT over $200K single); 0% LTCG up to
# $48,350 taxable income (single); standard deduction $15,750 (single, OBBBA); Social Security 6.2% employee + 6.2% employer on wages
# up to $176,100; Medicare 1.45% + 1.45%, no cap (+0.9% over $200K). $80K wage earner: income tax ≈ $9,050 + FICA $6,120 ≈ $15,170 (~19%).
# $80K long-term gains: ≈ 15% on ~$15,900 above the 0% band ≈ $2,385 (~3%). Buffett NYT op-ed Aug 2011: 17.4% vs ~36% average for his office.
# ProPublica (June 2021): 25 richest Americans' wealth grew $401B 2014–2018; paid $13.6B federal income tax; "true tax rate" 3.4%.
# Carried interest: typically 20% of profits; TCJA (2017) requires a 3-year holding period for long-term treatment.
SCENES_MODULE = "mg_ep5"
AMBIENT = "finance"
CAPTIONS = False
XFADE = 0.001
FADE = 0.001
GAP, TAIL = 0.3, 0.5
KOKORO_VOICE = "am_adam"
FINAL = "x264"
MUSIC_SEED = 8
PRON = {"IRS": "I R S", "401(k)": "four oh one K", "$80K": "eighty thousand dollars", "$80,000": "eighty thousand dollars",
        "$176,100": "a hundred seventy-six thousand one hundred dollars", "$401B": "four hundred and one billion dollars",
        "$13.6B": "thirteen point six billion dollars", "17.4%": "seventeen point four percent", "3.4%": "three point four percent",
        "3.8%": "three point eight percent", "6.2%": "six point two percent", "1.45%": "one point four five percent",
        "7.65%": "seven point six five percent", "%": " percent", "HSA": "H S A", "CEO": "C E O"}

LONG = [
    dict(scene="w_hook", text=[
        "If you earn your money from a job, the next dollar you make can be taxed at thirty percent or more.",
        "If you earn your money from owning things, a whole year of growth can be taxed at almost nothing.",
        "Same country. Same tax code. Two completely different rule books.",
        "In this video, I'll show you exactly how the system treats work and wealth differently, why it was built that way, and what you can actually do about it.",
    ]),
    dict(scene="w_two", text=[
        "Let's start with two people who each make $80,000 this year.",
        "The first is a nurse. Her $80K comes from a paycheck.",
        "The second is an investor. His $80K comes from selling stocks he held for more than a year.",
        "After the standard deduction, the nurse pays about nine thousand dollars in federal income tax, plus about six thousand more in Social Security and Medicare. Roughly fifteen thousand dollars, or nineteen percent of everything she earned.",
        "The investor? Most of his gain falls in the zero percent bracket for long-term gains. He pays about two thousand four hundred dollars. Around three percent. And no Social Security or Medicare tax at all.",
        "Same income. One pays more than six times as much. And that's not a loophole. That's the normal law.",
    ]),
    dict(scene="w_layers", args=dict(chap="1 · Taxes on work"), text=[
        "So why is a paycheck taxed so heavily? Because a wage gets hit by several layers at once.",
        "First, federal income tax, with brackets from ten percent all the way up to thirty-seven percent.",
        "Then Social Security, 6.2% of every dollar you earn, up to a cap. Then Medicare, 1.45%, with no cap at all.",
        "In most states, you add state income tax on top. In some states that's zero, in California it can go above thirteen percent.",
        "And there's a layer most people never see. Your employer pays another 7.65% on your wages. That's money that could have been your salary, but it goes straight to the government before it ever reaches you.",
        "Every layer comes out automatically, every single payday. You don't get to choose when to pay. You can't delay it. It's gone before you touch it.",
    ]),
    dict(scene="w_rates", args=dict(chap="2 · Taxes on wealth"), text=[
        "Now look at the rules for owning things.",
        "If you hold an investment for more than a year and sell it, the profit is a long-term capital gain. And it has its own rate schedule. Zero percent, fifteen percent, or twenty percent.",
        "Compare that to the schedule for work, which climbs to thirty-seven.",
        "High earners pay an extra 3.8% investment tax on top. But even then, the top rate on gains is far lower than the top rate on wages. And gains never pay Social Security or Medicare.",
        "So two dollars of income can be taxed at completely different rates, depending only on whether you worked for it or owned something that grew.",
    ]),
    dict(scene="w_cap", text=[
        "And here's a twist that makes the gap even bigger. That 6.2% Social Security tax stops at a cap.",
        "In 2025, it only applies to the first $176,100 of wages. Every dollar above that is taxed at zero for Social Security.",
        "A nurse earning eighty thousand dollars pays it on every paycheck, all year long.",
        "A CEO earning ten million dollars hits the cap in about the first week of January. For the other fifty-one weeks of the year, that tax simply stops.",
        "So the more you earn, the smaller the share of your income that goes to this tax.",
    ]),
    dict(scene="w_buffett", args=dict(chap="3 · The billionaire version"), text=[
        "One of the richest men in the world said this out loud.",
        "In 2011, Warren Buffett wrote in the New York Times that he paid a lower tax rate than his own secretary.",
        "He said his federal tax that year was about 17.4% of his taxable income. The twenty people in his office paid an average of around thirty-six percent.",
        "His secretary earned a salary. Buffett's income came mostly from investments. Different rule books.",
    ]),
    dict(scene="w_dollar", text=[
        "Which explains something that sounds crazy at first. Why some of the most famous CEOs have taken a salary of just one dollar.",
        "Mark Zuckerberg. Steve Jobs. Larry Page. A one dollar salary.",
        "It's not charity. A salary is the most heavily taxed money there is. Every dollar goes through all those layers we just saw.",
        "But their real wealth is in the shares they own. And growth in shares isn't taxed at all until it's sold.",
        "So the smart move, if you're a founder, is to take almost nothing as pay and let your ownership grow.",
    ]),
    dict(scene="w_unreal", text=[
        "And that's the biggest difference of all. The tax system mostly taxes income, not wealth.",
        "If your shares go up by a billion dollars, but you don't sell them, that growth isn't income. You owe nothing.",
        "In 2021, ProPublica reported on leaked IRS data about the twenty-five richest Americans.",
        "From 2014 to 2018, their combined wealth grew by about $401B. The federal income tax they paid over those years? About $13.6B.",
        "Compared to how much richer they got, that's a true tax rate of about 3.4%.",
        "And as we covered in earlier videos, they don't need to sell. They borrow against the shares to live, and when they die, the step-up in basis can wipe out the gains completely.",
    ]),
    dict(scene="w_carried", text=[
        "There's one more case worth knowing, because it blurs the line between working and owning.",
        "Private equity and hedge fund managers are often paid a share of the profits they make for their investors, typically twenty percent. It's called carried interest.",
        "That's payment for doing a job. But if the investments are held for more than three years, it's usually taxed as a long-term capital gain, at twenty percent plus 3.8%, instead of up to thirty-seven percent as regular income.",
        "Politicians from both parties have promised to close this for years. It's still here.",
    ]),
    dict(scene="w_why", args=dict(chap="4 · Why it's built this way"), text=[
        "So why would a country design a tax system like this? There are real arguments on both sides.",
        "Supporters say lower rates on gains reward people for saving and investing, which helps the economy grow.",
        "They point out that company profits are already taxed once at the corporate level, so taxing the gains on the shares again is a kind of double tax.",
        "And part of a long-term gain is just inflation, not real profit.",
        "Critics answer that the result is a system where work is taxed more heavily than wealth. Gains can go untaxed for an entire lifetime. And the biggest benefits flow to the people at the very top, who earn most of their money from what they own, not from a paycheck.",
        "Whichever side you're on, the rules are the rules. And once you understand them, you can start making them work for you.",
    ]),
    dict(scene="w_lessons", args=dict(chap="5 · What you can do", n=0), text=[
        "So here's what you can actually do.",
        "Lesson one. Own assets, not just a paycheck. Your wages pay the bills, but ownership is what gets the lower tax rates. Even a small, regular investment moves some of your money into the better rule book.",
    ]),
    dict(scene="w_lessons", args=dict(n=1), text=[
        "Lesson two. Pay attention to the one year mark. If you sell an investment you've held for a year or less, the profit is taxed just like your wages. Wait past one year, and it gets the lower long-term rates.",
    ]),
    dict(scene="w_lessons", args=dict(n=2), text=[
        "Lesson three. Use the tax shelters that are open to everyone. A 401(k), a traditional IRA, a Roth IRA, a health savings account. In a Roth, growth can come out completely tax-free in retirement. Peter Thiel famously turned a Roth IRA worth a few thousand dollars into billions.",
    ]),
    dict(scene="w_lessons", args=dict(n=3), text=[
        "And lesson four. Know about the zero percent bracket. If your taxable income is low enough, under about forty-eight thousand dollars for a single person in 2025, your long-term gains can be taxed at zero. Retirees and people in a low income year can use this to sell investments without paying anything.",
    ]),
    dict(scene="w_outro", text=[
        "The rich don't pay less tax because they found a secret trick. They pay less because most of their money comes from owning, and the law treats owning far more gently than working.",
        "You don't need a billion dollars to use the same rule book. You just need to start owning something.",
        "So tell me in the comments. Should work and wealth be taxed the same? I read every one.",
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


SFX = [(_i("w_hook"), "riser", 0.0), (_i("w_hook"), "hit", 3.4), (_i("w_two"), "ching", 8.0), (_i("w_layers"), "pop", 3.0),
       (_i("w_rates"), "pop", 4.0), (_i("w_cap"), "hit", 8.0), (_i("w_buffett"), "pop", 3.0), (_i("w_dollar"), "ching", 9.0),
       (_i("w_unreal"), "hit", 10.0), (_i("w_carried"), "pop", 3.0), (_i("w_why"), "riser", 2.0), (_i("w_outro"), "pop", 3.0)]


def thumb(S, c):
    S.thumbnail5(c)
