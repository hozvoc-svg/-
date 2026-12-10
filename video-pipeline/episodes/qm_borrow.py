# The Quiet Money, episode 3: "How the Rich Borrow Against Stock, and When It Blows Up" (long-form, ~9 min).
# Facts: securities-based lending / margin loans; Tesla & Oracle proxy statements (pledged shares);
# Aubrey McClendon sold ~31.5M Chesapeake shares to meet margin calls (Oct 2008); Archegos collapse (Mar 2021):
# ~$20B of block trades, Credit Suisse lost ~$5.5B, banks >$10B in total; S&P 500 peak-to-trough ~-57% (2007-09),
# ~-34% (2020), ~-25% (2022); Fed funds near 0% in early 2022 to 5.25-5.5% by July 2023.
SCENES_MODULE = "finance_scenes3"
AMBIENT = "finance"
CAPTIONS = False
XFADE = 0.3
FADE = 0.001
GAP, TAIL = 0.3, 0.5
KOKORO_VOICE = "am_adam"
FINAL = "x264"
MUSIC_SEED = 3
PRON = {"IRS": "I R S", "CEO": "C E O", "S&P 500": "S and P five hundred", "LTV": "loan to value",
        "$500,000": "five hundred thousand dollars", "$1,000,000": "one million dollars", "%": " percent"}

LONG = [
    # ---------- cold open ----------
    dict(scene="story_mcc", text=[
        "In October 2008, the co-founder and CEO of one of America's biggest natural gas companies lost almost his entire stake in just a few days.",
        "He didn't want to sell. He didn't decide to sell. His lenders sold for him.",
        "Aubrey McClendon had borrowed against his own shares. When the stock crashed, the margin calls came, and about thirty-one and a half million shares were gone.",
    ]),
    dict(scene="title3", text=[
        "Borrowing against your stock is the secret weapon of the very rich. It's how they live on millions while paying almost no income tax.",
        "But it has a dark side, and almost nobody talks about it. Today, we'll cover both.",
        "How the loan works, the one number that decides everything, two real stories of how it went wrong, and what you should know before you ever try it yourself.",
    ]),
    # ---------- chapter 1 ----------
    dict(scene="borrow_bank", args=dict(chap="1 · How the loan works"), text=[
        "Let's start with how it works. You own shares. Instead of selling them, you pledge them to a bank or a broker as collateral.",
        "In return, they give you cash. A line of credit you can draw from whenever you want.",
        "For regular investors, it's usually called a margin loan, or a securities-based line of credit.",
    ]),
    dict(scene="need_cash", text=[
        "Why would someone worth billions need a loan at all? Because billionaires have bills too. Houses, jets, staff, taxes on property, new investments.",
        "But almost all of their money is tied up in shares. And they really, really don't want to sell them.",
    ]),
    dict(scene="sell_tax", text=[
        "Because selling has a price. In the US, long-term gains can be taxed at up to twenty percent, plus a three point eight percent investment tax on top.",
        "On a billion-dollar sale, that's more than two hundred million dollars gone. A loan avoids that bill completely, at least for now.",
    ]),
    dict(scene="loan_not_income", text=[
        "Here's why the rich love it. A loan is not income. You have to pay it back, so the IRS doesn't tax it.",
        "If you sold a hundred million dollars of stock, you could owe more than twenty million in tax. If you borrow it instead, the tax bill is zero.",
    ]),
    dict(scene="filings", text=[
        "And this isn't a rumor. Public companies have to disclose when top executives pledge their shares.",
        "Tesla's filings have shown Elon Musk pledging large amounts of stock for personal loans. Oracle's filings have shown Larry Ellison doing the same.",
    ]),
    dict(scene="loan_math", text=[
        "When markets rise, the math looks almost magical.",
        "Your portfolio grows seven percent a year. Your loan costs four. The gap is yours, and you never paid income tax on the cash you spent.",
    ]),
    # ---------- chapter 2 ----------
    dict(scene="ltv", args=dict(chap="2 · The number that matters"), text=[
        "But every one of these loans has a number attached to it. It's called loan-to-value.",
        "Say your portfolio is worth one million dollars and you borrow $500,000. Your loan-to-value is fifty percent.",
        "For a diversified portfolio, lenders often allow somewhere around fifty to seventy percent. For a single stock, usually much less.",
        "And past that limit, there's a red line. Cross it, and the friendly loan turns into something else entirely.",
    ]),
    dict(scene="drop", text=[
        "Here's the problem. Your loan stays the same, but your portfolio doesn't.",
        "If the market falls thirty percent, that one million becomes seven hundred thousand. Your $500,000 loan is now more than seventy percent of everything you own.",
        "Notice what happened. You didn't borrow another dollar. You didn't do anything wrong. The market simply moved.",
        "That's the red line. And that's when the phone rings.",
    ]),
    dict(scene="risk", text=[
        "It's called a margin call. The lender demands that you fix it, usually fast.",
        "You can add cash. You can add more shares as collateral. Or, if you can't, they sell your shares for you.",
    ]),
    # ---------- chapter 3 ----------
    dict(scene="crashes", args=dict(chap="3 · Crashes are not rare"), text=[
        "And a thirty percent drop is not some once-in-a-century event.",
        "From 2007 to 2009, the S&P 500 fell about fifty-seven percent. In early 2020, about thirty-four percent in a few weeks. In 2022, about twenty-five percent.",
        "A single stock can fall much further, much faster. That's why lenders are so careful with them.",
    ]),
    dict(scene="forced", text=[
        "And here's the cruel part. A forced sale usually happens at the worst possible moment, near the bottom, when prices are lowest.",
        "Lenders can often sell without asking you first.",
        "And the irony? Selling those shares can trigger the exact capital gains tax the whole loan was meant to avoid.",
    ]),
    # ---------- chapter 4 ----------
    dict(scene="story_mcc", args=dict(chap="4 · When it blew up"), text=[
        "That's exactly what happened in 2008. As natural gas prices and the stock collapsed, McClendon's lenders issued margin calls.",
        "In a matter of days, he was forced to sell nearly all of his shares in the company he built.",
    ]),
    dict(scene="archegos", text=[
        "And it's not just individuals. In March 2021, a private investment firm called Archegos had built enormous positions using borrowed money.",
        "When a few of its stocks fell, the banks demanded more collateral. Archegos couldn't pay.",
        "The banks dumped roughly twenty billion dollars of stock in a few days. Credit Suisse alone lost about five and a half billion. In total, the banks lost more than ten billion.",
        "Borrowed money makes the good times better. And the bad times catastrophic.",
    ]),
    dict(scene="rates", text=[
        "There's one more risk, and it's quieter. The cost of the loan itself.",
        "In early 2022, US interest rates were close to zero. In under two years, the Federal Reserve pushed them above five percent.",
        "Most of these loans have floating rates. So the four percent loan in our example could suddenly cost a lot more, every single year.",
        "And when the loan costs more than your investments earn, the beautiful math from earlier quietly flips against you.",
    ]),
    # ---------- chapter 5 ----------
    dict(scene="safe_vs_risky", args=dict(chap="5 · Why billionaires survive"), text=[
        "So why doesn't this blow up for every billionaire?",
        "Because the smart ones borrow a tiny slice of what they own. Often just a few percent, nowhere near the limit.",
        "Their wealth is spread over many assets, and they keep plenty of cash. A thirty percent drop is painful, but it doesn't trigger anything.",
        "The people who get hurt are the ones who borrow close to the limit, against one stock, with no cushion.",
        "In other words, the strategy itself isn't the danger. Greed is. Borrowing as much as the bank allows is exactly what turns a normal market drop into a disaster.",
    ]),
    dict(scene="scale", text=[
        "And remember, scale changes everything. Three percent of a fifty thousand dollar portfolio is fifteen hundred dollars.",
        "Three percent of a hundred billion dollar fortune is three billion. For a regular investor, this strategy simply doesn't do the same thing.",
    ]),
    dict(scene="rollover", text=[
        "For the very rich, the loan can roll over for decades, and in many cases it's eventually repaid after death, with shares that got a stepped-up basis.",
        "That last step, the death loophole, is the topic of our next video.",
    ]),
    # ---------- chapter 6 ----------
    dict(scene="takeaways3", args=dict(chap="6 · If you ever borrow", n=0), text=[
        "So what does this mean for you? If you ever consider borrowing against your investments, here's what to remember.",
        "One. A loan isn't taxed as income, but it's not free money. You pay interest, and the interest rate can change.",
    ]),
    dict(scene="takeaways3", args=dict(n=1), text=[
        "Two. Keep the loan small. The further you are from the limit, the bigger the crash you can survive without a margin call.",
    ]),
    dict(scene="takeaways3", args=dict(n=2), text=[
        "Three. Never borrow against a single stock. One bad earnings report can wipe out the cushion in a day.",
        "That's exactly how most of the famous blowups started: too much debt, tied to too few positions.",
    ]),
    dict(scene="takeaways3", args=dict(n=3), text=[
        "And four. Keep cash on the side, so that if a margin call ever comes, you can pay it instead of being forced to sell at the bottom.",
        "And before you sign anything, read exactly when your lender is allowed to sell your shares. That one paragraph matters more than the interest rate.",
    ]),
    dict(scene="outro", text=[
        "The rich use debt as a tool. The ones who stay rich treat it with a lot of respect.",
        "So tell me in the comments. Would you ever borrow against your investments? I read every one.",
        "Subscribe to The Quiet Money, because next time we're opening the most powerful step of the playbook: the death loophole.",
        "This video is for education only, and not financial advice.",
    ]),
]
SHORT = []
for _s in LONG:
    if _s.get("args", {}).get("chap"):
        _s["chapter"] = _s["args"]["chap"].split("· ")[-1]


def _i(name, k=0):
    return [i for i, sg in enumerate(LONG) if sg["scene"] == name][k]


SFX = [(_i("story_mcc"), "hit", 0.3), (_i("title3"), "riser", 0.0), (_i("title3"), "hit", 1.0),
       (_i("loan_not_income"), "hit", 0.4), (_i("ltv"), "pop", 3.0), (_i("drop"), "glitch", 9.0),
       (_i("risk"), "hit", 0.5), (_i("crashes"), "pop", 3.0), (_i("forced"), "hit", 1.0),
       (_i("archegos"), "hit", 0.5), (_i("rates"), "riser", 6.0), (_i("safe_vs_risky"), "ching", 5.0),
       (_i("outro"), "pop", 3.0)]


def thumb(S, c):
    S.thumbnail3(c)
