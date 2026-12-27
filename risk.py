"""Fixed-ratio deal risk. All prices and probabilities are illustrative."""
import random
from statistics import mean
from math import exp, sqrt

RATIO = 1.7234

def pnl(close, price, target=165, buyer=100, broken=125, cost=2):
    """Long one target and short RATIO buyer shares at inception."""
    proceeds = RATIO * price if close else broken
    return proceeds - target + RATIO * (buyer - price) - cost

def simulate(prob, seed=42, n=50000):
    rng = random.Random(seed)
    outcomes = []
    for _ in range(n):
        close = rng.random() < prob
        sigma = .35 * sqrt(.5)
        price = 100 * exp(rng.gauss(0, sigma) - sigma**2 / 2)
        outcomes.append(pnl(close, price))
    outcomes.sort()
    return mean(outcomes), mean(outcomes[:max(1,n//20)])

if __name__ == '__main__':
    print('Close probability | Mean P&L | Worst 5% mean (USD)')
    for p in (.75, .85, .90, .95, 1):
        avg, tail = simulate(p)
        print(f'{p:17.0%} | {avg:8.2f} | {tail:8.2f}')
