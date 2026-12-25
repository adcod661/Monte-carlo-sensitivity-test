# Monte-carlo-sensitivity-test
A Monte Carlo sensitivity analysis was developed to evaluate the robustness of the portfolio optimisation model to uncertainty in estimated expected asset returns.

The analysis performs 1,000 simulations, introducing random perturbations to the expected returns while preserving their specified covariance structure. The portfolio is reoptimised during each simulation, generating an empirical distribution of optimal portfolio weights for each asset.

The standard deviation of each asset's weight distribution is used as a measure of sensitivity. A higher standard deviation indicates that the optimal allocation is more sensitive to changes in expected returns, whereas a lower standard deviation indicates a more robust allocation.

I first created a normal distribution of the expected return which I would use to pick an expected return for each simulation based of how likely it is to actually happen.
I did this by using Cholesky decomposition on the covariance matrix of the estimated mean to get L and its transpose
```math
\Sigma = LL^T
```

