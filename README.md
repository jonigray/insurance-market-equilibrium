# Car Insurance Market: Equilibrium Simulation

A Python translation of an original MATLAB simulation built for my economics dissertation, *"Equilibrium in Insurance Markets: Extensions of Classical Paradigms"* (University of Glasgow, 2020). 

The model simulates a competitive insurance market, where consumers differ by risk type and risk aversion, and finds the market's equilibrium prices via an iterative price-adjustment algorithm.

## What it does

- Generates a population of consumers from a bivariate lognormal distribution, with correlated risk type (`mu`) and risk aversion (`v`).
- Computes each consumer's utility for a set of insurance contracts at varying coverage levels, and which contract they'd choose.
- Iteratively adjusts contract prices toward the point where every contract breaks even (zero profit per person): a competitive market equilibrium.
- Produces the consumer-population chart, the price-convergence chart, and a final summary of equilibrium prices, demand, and profit per contract.

## Running it

```bash
pip install -r requirements.txt
python main.py
```

## File overview

| File | Purpose |
|---|---|
| `config.py` | All model and solver parameters in one place |
| `population.py` | Generates the simulated consumer population |
| `utility.py` | Consumer utility, firm cost, and profit-per-contract functions |
| `iterations.py` | The price-adjustment loop that finds equilibrium |
| `main.py` | Driver script: runs everything, produces charts and the summary |
