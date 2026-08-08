import numpy as np

### population settings ###
K = 100                 # grid size (K*K = 10,000 consumer types)
mean_log_mu = 8.4
var_log_mu = 0.76
mean_log_v = 11
var_log_v = 1.2
rho = 0.9               # correlation between log(mu) and log(v)
seed = 42               # reproducibility

rng = np.random.default_rng(seed)

### model settings ###
n_contracts = 4

### iteration settings ###
tolerance = 0.01
iterations = 20000
coefficient = 0.00155