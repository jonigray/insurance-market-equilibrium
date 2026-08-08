import numpy as np

from population import mu, v, n_types
from config import n_contracts

# based on the number of contracts, space contract coverage between 0 (no cover) and 1 (full cover) 
x = np.linspace(0, 1, n_contracts)

# set each contract's initial prices at a scale of the coverage level * the populations mean expected loss
p0 = mu.mean() * x

# create utility function
def utility(x, mu, v, p):
    mu_col = mu[:, None]    # shape (n_types, 1)
    v_col = v[:, None]      # shape (n_types, 1)
    x_row = x[None, :]      # shape (1, n_contracts)
    p_row = p[None, :]      # shape (1, n_contracts)

    # broadcasting (n_types, 1) against (1, n_contracts) to get (n_types, n_contracts)
    # every consumers utility for every contract, in one array

    expected_loss_covered = x_row * mu_col
    peace_of_mind = 0.5 * (1 - (1 - x_row) ** 2) * v_col
    return expected_loss_covered + peace_of_mind - p_row

def cost(x, mu):
    return x[None, :] * mu[:, None]

def profit_per_contract(x, mu, v, p):
    U = utility(x, mu, v, p)
    C = cost(x, mu)
    chosen = np.argmax(U, axis=1) # each consumers utility maximising contract

    profit_per_person = np.zeros(n_contracts)
    for j in range(n_contracts):
        in_contract_j = chosen == j
        if in_contract_j.any():
            average_cost_j = C[in_contract_j, j].mean()
            profit_per_person[j] = p[j] - average_cost_j
        # else: nobody chose contract j this round -- leave its profit signal at 0
    return profit_per_person, chosen