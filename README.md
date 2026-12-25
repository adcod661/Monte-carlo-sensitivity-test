# Monte-carlo-sensitivity-test
A Monte Carlo sensitivity analysis was developed to evaluate the robustness of the portfolio optimisation model to uncertainty in estimated expected asset returns.

The analysis performs 1,000 simulations, introducing random perturbations to the expected returns while preserving their specified covariance structure. The portfolio is reoptimised during each simulation, generating an empirical distribution of optimal portfolio weights for each asset.

The standard deviation of each asset's weight distribution is used as a measure of sensitivity. A higher standard deviation indicates that the optimal allocation is more sensitive to changes in expected returns, whereas a lower standard deviation indicates a more robust allocation.

I first created a normal distribution of the expected return which I would use to pick an expected return for each simulation based of how likely it is to actually happen.
I did this by using Cholesky decomposition on the covariance matrix of the estimated mean to get L and its transpose.
```math
\Sigma = LL^T
```
I then created a z distribution where each vector represents a shock, the bigger the number the bigger the shock.
```math
\mathbf{z} \sim \mathcal{N}(\mathbf{0},I)
```
I transformed these shocks into correlated shocks
```math
\boldsymbol{\epsilon} = L\mathbf{z}
```
then we generate the expected returns
```math
\boldsymbol{\mu}_{sim} =
\boldsymbol{\mu}+L\mathbf{z}
```
this generates accurate shocks as larger shock are less likely.
```math
\boldsymbol{\mu}_{sim} =
\boldsymbol{\mu}+L\mathbf{z}
```
so we ultimately get a multivariate normal distribution of the expected returns which is more accurate than a regular normal distribution as it accounts for the correlation between assets.
```math
\boldsymbol{\mu}_{sim}
\sim \mathcal{N}(\boldsymbol{\mu},\Sigma)
```
I find the optimum weights in each simulation and add the weights to an empty list.
I create a matrix of optimum weights in each simulation for each asset and then plotted a histogram for each asset with the weight on the x axis and frequency each weight appeared in each simulation essentially giving me a probability distribution of the optimum weights.

I recorded the mean optimum weight, standard deviation of optimum weights and sensitivity for each asset.
I worked out the sensitivity by assuming a standard deviation <0.05 is low, 0.05<x<0.1 is medium, 0.1<x<0.2 is high.


