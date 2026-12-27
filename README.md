# AMD / Xilinx | What does a fixed exchange ratio hedge?

AMD offered 1.7234 shares per Xilinx share. The proposed ownership split was about 74% for existing AMD holders and 26% for Xilinx holders. AMD projected $300m in operating efficiencies within 18 months of closing. These were management expectations at announcement.

[Primary source: AMD merger filing, October 2020](https://ir.amd.com/financial-information/sec-filings/content/0001193125-20-277471/0001193125-20-277471.pdf#page=150)

## Deal assessment

Xilinx's programmable chips could extend AMD's processor offering to workloads where customers need to adapt hardware after deployment. The commercial test is whether shared customers buy both products. A useful diligence exercise would compare joint design wins with the two standalone sales pipelines to avoid counting existing orders as synergy. Separately, compare procurement savings with integration costs before assigning value to management's target. Paying in shares leaves sellers exposed to both the upside and execution risk through their minority stake.

## Reproduce the experiment

Run python risk.py and python -m unittest with Python 3.10+ from this folder. No packages required. See results.txt for the seeded run. Only the exchange ratio comes from the deal. This is a hypothetical simulation, not a historical backtest.

Assume one target share costs $165, the buyer starts at $100 and combined costs are $2. Shorting 1.7234 buyer shares offsets the stock delivered on completion. Net payoff is $5.34 regardless of the closing buyer price. If the deal breaks, the target is assumed to be worth $125 and the short must be covered. At a $100 buyer price the loss is $42. A $10 buyer rally increases that loss by $17.234.

Across 50,000 draws per scenario, the six-month buyer price follows a lognormal distribution with 35% annual volatility and zero expected price change, independent of completion. The analytical break-even probability is 42 / 47.34 = 88.72%. At 90% completion the expected gain is just $0.61 per target share. The simulation gives $0.57 and a mean loss of $76.13 in the worst 5% of draws.

## What changes the conclusion?

At a $110 conditional average buyer price on failure, the break-even probability rises to 91.73%. The 90% case turns negative. Estimating the joint price response on failure matters even if the completion hedge is exact. The baseline omits varying borrow costs, dividends, margin calls and uncertain timing. No probabilities are empirical estimates.
