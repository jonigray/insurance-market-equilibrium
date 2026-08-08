import matplotlib.pyplot as plt
from config import tolerance, iterations, coefficient
from population import mu, v, plot_population
from utility import x, p0
from iterations import run_iterations

# price every contract iteration on one chart
def plot_convergence(price_history, x):
    fig, ax = plt.subplots(figsize=(7, 5))
    for j, coverage in enumerate(x):
        ax.plot(price_history[:, j], label=f"x = {coverage:.3f}")
    ax.set_xlabel("Iteration")
    ax.set_ylabel("Price")
    ax.set_title("Price convergence to equilibrium")
    ax.legend()
    fig.tight_layout()
    return fig 

def print_summary(result, x, tolerance, iterations):
    converged = result["n_iterations_run"] < iterations
 
    print()
    print("=== Equilibrium Summary ===")
    if converged:
        print(f"Converged after {result['n_iterations_run']} iterations "
              f"(worst profit/person fell under tolerance={tolerance}).")
    else:
        print(f"Did NOT converge within {iterations} iterations "
              f"(tolerance={tolerance} not reached -- treat results as provisional).")
    print()
    print(f"{'Coverage':>10} {'Price':>12} {'Consumers':>12} {'Profit/person':>15}")
    for j, coverage in enumerate(x):
        print(f"{coverage:>10.3f} {result['prices'][j]:>12.2f} "
              f"{result['demand'][j]:>12d} {result['profit_per_person'][j]:>15.2f}")

if __name__ == "__main__":
    # 1. population chart
    fig_population = plot_population(mu, v)
    fig_population.savefig("outputs/output_population.png", dpi=150)
 
    # 2. run the equilibrium solver
    result = run_iterations(x, p0, tolerance, iterations, coefficient)
 
    # 3. convergence chart
    fig_convergence = plot_convergence(result["price_history"], x)
    fig_convergence.savefig("outputs/output_convergence.png", dpi=150)
 
    # 4. final print summary
    print_summary(result, x, tolerance, iterations)