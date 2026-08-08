import numpy as np
import matplotlib.pyplot as plt

from config import K, mean_log_mu, var_log_mu, mean_log_v, var_log_v, rho, seed, rng

# build covariance matrix 
sigma_log_mu = np.sqrt(var_log_mu)
sigma_log_v = np.sqrt(var_log_v)
cov_log = rho * sigma_log_mu * sigma_log_v

mean_vector = [mean_log_mu, mean_log_v]
cov_matrix = [[var_log_mu, cov_log],
              [cov_log, var_log_v]]

# draw (log(mu), log(v)) from bivariate normal
n_types = K*K       # 10,000 consumer types
consumer_log_pairs = rng.multivariate_normal(mean_vector, cov_matrix, size=n_types)
log_mu = consumer_log_pairs[:, 0]
log_v = consumer_log_pairs[:, 1]

# exponentiate to get the actual traits
mu = np.exp(log_mu)
v = np.exp(log_v)

def plot_population(mu, v):
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(mu, v, s=8, alpha=0.4, color="purple", edgecolor="none")
    ax.set_xlabel(r"$\mu$ = risk type (expected loss)")
    ax.set_ylabel(r"$\nu$ = risk aversion")
    ax.set_title(r"Simulated population: $\mu$ vs $\nu$")
    fig.tight_layout()
    return fig