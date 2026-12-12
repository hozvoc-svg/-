# The Quiet Money, episode 4: "The Death Loophole Worth Billions" — step-up in basis (motion-graphics style, variant: magenta / iris / waves).
# Facts: IRC §1014 (basis of inherited property = fair market value at death); top federal estate tax rate 40%;
# basic exclusion $15M per person from 2026 (about $30M for a married couple); carryover basis enacted in 1976 and repealed in
# 1980 before taking effect; 2010: estate tax repealed for one year with optional modified carryover basis; 2021 American
# Families Plan proposed ending step-up for gains over $1M per person (not enacted).
SCENES_MODULE = "mg_ep4"
AMBIENT = "finance"
CAPTIONS = False
XFADE = 0.001
FADE = 0.001
GAP, TAIL = 0.3, 0.5
KOKORO_VOICE = "am_adam"
FINAL = "x264"
MUSIC_SEED = 5
PRON = {"IRS": "I R S", "§ 1014": "section ten fourteen", "$999M": "nine hundred ninety-nine million dollars",
        "$500K": "five hundred thousand dollars", "$600K": "six hundred thousand dollars", "$100K": "a hundred thousand dollars",
        "%": " percent"}

LONG = [
    dict(scene="d_hook", text=[
        "There's a tax break in America worth tens of billions of dollars every single year.",
        "It's completely legal. Anyone can use it. But there's a catch.",
        "To get it, you have to die.",
        "It's the final and most powerful step of the billionaire tax playbook, and once you understand it, a lot of things about how the rich plan their money suddenly make sense.",
    ]),
    dict(scene="d_growth", text=[
        "Imagine you buy shares for one million dollars. You hold them for decades, and they grow to one billion.",
        "If you sold them while you're alive, you'd owe tax on nine hundred and ninety-nine million dollars of profit.",
        "At a twenty percent rate, plus the extra investment tax, that's well over two hundred million dollars.",
        "But if you simply hold them until the day you die, something strange happens to that tax bill.",
    ]),
    dict(scene="d_reset", text=[
        "When your heirs inherit the shares, the tax code treats them as if they bought them on the day you died, at full value.",
        "Their cost resets to one billion dollars. If they sell the next morning, the taxable gain is basically zero.",
        "Decades of growth. Nine hundred and ninety-nine million dollars of profit. Never taxed as income. Ever.",
    ]),
    dict(scene="d_basis", args=dict(chap="1 · What basis means"), text=[
        "To see why this matters so much, you need one boring-sounding word. Basis.",
        "Your basis is basically what you paid for something.",
        "When you sell, you don't pay tax on the whole price. You pay tax on the difference between what you sold it for and your basis.",
        "Buy for a hundred thousand, sell for six hundred thousand, and the $500K in between is your taxable gain.",
        "So whoever controls the basis controls the tax bill.",
        "Keep that idea in mind, because the rest of this video is really about one thing: what happens to your basis when you die.",
    ]),
    dict(scene="d_law", text=[
        "And here's the rule that changes everything. It's in the tax code, section § 1014.",
        "It says that when you inherit an asset, your basis isn't what the person who died paid. It's what the asset was worth on the day they died.",
        "Lawyers call it the step-up in basis. The gain doesn't get deferred. It simply disappears.",
        "It works for stocks, real estate, a family business, even art and collectibles. Almost anything that has grown in value can get a fresh basis at death.",
    ]),
    dict(scene="d_reset", args=dict(chap="2 · Why the rich love it"), text=[
        "For most families, that's a nice bonus. For the very rich, it's the foundation of the entire plan.",
        "Because the richest people don't live on a salary. Their wealth is mostly shares that have grown for decades, and they almost never sell.",
        "If they never sell while they're alive, and the gains vanish when they die, those gains are never taxed as income at all.",
    ]),
    dict(scene="d_growth", text=[
        "Think about the scale of this. Many of the biggest fortunes in America were built by founders who started a company and held the shares for forty or fifty years.",
        "Almost all of that wealth is unrealized gain. Growth that was never sold, and so never taxed.",
        "When those founders pass away, the step-up can erase all of it in a single moment. Billions of dollars of gains, gone from the tax system, permanently.",
    ]),
    dict(scene="d_playbook", text=[
        "This is the last step of a strategy called Buy, Borrow, Die.",
        "Buy assets that grow. Borrow against them to live, instead of selling. And let the step-up wipe out the gains at death.",
        "The heirs often sell a small slice of the stepped-up shares to pay off the old loans, and keep the rest. We covered the borrowing part in our last video.",
    ]),
    dict(scene="d_estate", args=dict(chap="3 · The estate tax"), text=[
        "Now, you might be thinking: wait, isn't there an estate tax? Yes, there is.",
        "The top estate tax rate in the US is forty percent. That sounds huge.",
        "But in 2026, each person can leave about fifteen million dollars completely free of estate tax. A married couple, about thirty million.",
        "So only a tiny fraction of families ever pay it. And the ones who could, often use trusts and planning to shrink the bill dramatically.",
        "Even when estate tax is paid, the step-up still wipes out the income tax on all that growth.",
        "And for married couples, it gets even better. When one spouse dies, assets passing to the other spouse generally owe no estate tax at all, and in many cases they still get a step-up.",
    ]),
    dict(scene="d_timeline", args=dict(chap="4 · Why it's still here"), text=[
        "So why hasn't anyone closed it? People have tried, more than once.",
        "In 1976, Congress actually passed a law to replace the step-up with something called carryover basis, where heirs keep the original cost. It was so unpopular and complicated that it was repealed before it ever took effect.",
        "In 2010, the estate tax briefly disappeared for one year, and estates could choose carryover basis instead.",
        "And in 2021, a White House plan proposed ending the step-up for gains above one million dollars per person. It never became law.",
        "Every attempt runs into the same wall. The rule is old, it's popular with families who own homes and farms, and the people who benefit most have plenty of lobbyists.",
    ]),
    dict(scene="d_debate", text=[
        "To be fair, there are real arguments on both sides.",
        "People who want to keep it say heirs already face the estate tax, so taxing the gains too would hit families twice. They point out that records of what grandpa paid in 1960 are often lost. And they worry about family farms and small businesses that would have to be sold to pay the bill.",
        "People who want to end it say that for the richest families, these gains are never taxed by anyone, ever. That the benefit flows mostly to the very top. And that it costs the government tens of billions of dollars every year.",
    ]),
    dict(scene="d_house", args=dict(chap="5 · It's not just for billionaires"), text=[
        "Here's the part that matters for normal families. The step-up isn't just for billionaires.",
        "Say your parents bought a house in 1985 for a hundred thousand dollars, and today it's worth six hundred thousand.",
        "If they give you the house while they're alive, you keep their old basis of $100K. Sell it, and you could owe tax on a $500K gain.",
        "But if you inherit the same house, the basis steps up to $600K. Sell it for that, and the taxable gain is zero.",
        "Same house. Same family. A completely different tax bill, just because of the timing.",
        "That's why tax advisers often tell older parents to think twice before gifting property that has gone up a lot in value.",
    ]),
    dict(scene="d_lessons", args=dict(chap="6 · What you can use", n=0), text=[
        "So what can you actually take from this?",
        "Lesson one. For long-term investments, holding can beat selling. Every time you sell, you trigger a tax. Assets you keep for life can pass on with a fresh basis.",
    ]),
    dict(scene="d_lessons", args=dict(n=1), text=[
        "Lesson two. Gifting assets that have grown a lot can actually cost your family money, because the old basis travels with the gift. Sometimes waiting is better.",
        "Gifting cash, or assets that haven't grown much, is a different story. The key is to know the difference before you sign anything.",
    ]),
    dict(scene="d_lessons", args=dict(n=2), text=[
        "Lesson three. Keep records of what you paid for investments and property. Your basis is what saves you money, and nobody else will track it for you.",
    ]),
    dict(scene="d_lessons", args=dict(n=3), text=[
        "And lesson four. If your family has a big estate, talk to an estate lawyer early. The rules are complicated, and the rich never figure this out alone.",
        "The billionaires have teams of lawyers working on this for decades. You don't need a team. You just need to know the rule exists.",
    ]),
    dict(scene="d_outro", text=[
        "The step-up in basis might be the most expensive sentence in the whole tax code. And most people have never heard of it.",
        "Now you know how it works, why the richest families plan their whole lives around it, and how it can help your own family too.",
        "So tell me in the comments. Should the step-up be ended, or is it fair to families? I read every one.",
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


SFX = [(_i("d_hook"), "riser", 0.0), (_i("d_hook"), "hit", 2.0), (_i("d_growth"), "ching", 10.0), (_i("d_reset"), "hit", 3.0),
       (_i("d_basis"), "pop", 5.0), (_i("d_law"), "pop", 4.0), (_i("d_playbook"), "riser", 2.0), (_i("d_estate"), "hit", 4.0),
       (_i("d_timeline"), "pop", 3.0), (_i("d_house"), "ching", 12.0), (_i("d_outro"), "pop", 3.0)]


def thumb(S, c):
    S.thumbnail4(c)
