import numpy as np
from config import tolerance, iterations, coefficient
from population import mu, v
from utility import x, p0, profit_per_contract, n_contracts


def run_iterations(x, p0, tolerance, iterations, coefficient):

    p = p0.copy()

    price_history = np.zeros((iterations, n_contracts))
    profit_history = np.zeros((iterations, n_contracts))

    for i in range(iterations):
        profit_per_person, chosen = profit_per_contract(x, mu, v, p)

        price_history[i] = p
        profit_history[i] = profit_per_person

        # stop before adjusting, so the recorded history matches the final prices
        if np.max(np.abs(profit_per_person)) < tolerance:
            break

        p = np.maximum(0, p - profit_per_person * coefficient)

    n_run = i + 1
    demand = np.bincount(chosen, minlength=n_contracts)

    return {
        "prices": p,
        "demand": demand,
        "profit_per_person": profit_per_person,
        "n_iterations_run": n_run,
        "price_history": price_history[:n_run],
        "profit_history": profit_history[:n_run],
    }