import numpy as np
import pandas as pd
import datetime as dt
import matplotlib.pyplot as plt
from main import optimize, risk_free_rate, cov_matrix, tickers, standard_error, log_returns, mean_returns

mean_covariance=(cov_matrix*252)/len(log_returns)
L=np.linalg.cholesky(mean_covariance)
Z=np.random.normal(0,1,size= (1000, len(tickers)))

simulated_return=mean_returns.to_numpy()+ (Z @ L.T)
simulation_results = []

for each_return in simulated_return:
    weights=optimize(each_return,cov_matrix,risk_free_rate)

    simulation_results.append(weights)

opt_weight_distribution=pd.DataFrame(simulation_results, columns=tickers)
print(opt_weight_distribution.std())
print(opt_weight_distribution.mean())
results=pd.DataFrame({
    "Mean weight": opt_weight_distribution.mean(),
    "Standard deviation": opt_weight_distribution.std(),
    "Median weight": opt_weight_distribution.median(),


})


for ticker in opt_weight_distribution.columns:
    if opt_weight_distribution[ticker].std() > 0 and opt_weight_distribution[ticker].std() < 0.05:
        results.loc[ticker,"sensitivity"]="Low"
    if opt_weight_distribution[ticker].std() > 0.05 and opt_weight_distribution[ticker].std() < 0.1:
        results.loc[ticker, "sensitivity"] = "Medium"
    if opt_weight_distribution[ticker].std() >0.1  and opt_weight_distribution[ticker].std() < 0.2:
        results.loc[ticker,"sensitivity"]="High"
    if opt_weight_distribution[ticker].std() > 0.2 and opt_weight_distribution[ticker].std() < 0.25:
        results.loc[ticker,"sensitivity"]="Very High"

print(results)
plt.figure(figsize=(14, 4))
for ticker in tickers:
    plt.hist(
        opt_weight_distribution[ticker],
        bins=30,
        edgecolor="white",
        alpha=0.5,
        rwidth=0.95,
        range=(0, 0.5),
        label=ticker
    )

plt.xlabel("Weight")
plt.ylabel("Frequency")
plt.grid(False)
plt.legend()
plt.tight_layout()
plt.show()



