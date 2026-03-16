# Portfolio Analytics: Markowitz Efficient Frontier

A robust, vectorized Python engine for fetching real-time market data and calculating the risk-return tradeoff for a custom basket of equities. Built to simulate and visualize the Efficient Frontier using Modern Portfolio Theory.

## Key Features
- **Automated Data Pipeline:** Fetches and cleans historical adjusted closing prices via the `yfinance` API, handling missing data logically (forward-filling).
- **Vectorized Monte Carlo Simulation:** Generates 1,000 random portfolio weightings in milliseconds using `numpy` linear algebra, strictly avoiding inefficient `for`-loops.
- **Advanced Risk Metrics:** Calculates annualized expected returns, covariance matrices, and Sharpe Ratios dynamically.
- **Visualization:** Plots the Efficient Frontier, identifying and highlighting the *Global Minimum Variance* and *Maximum Sharpe Ratio* portfolios.

## Tech Stack
- **Data Manipulation:** `pandas`, `numpy`
- **Financial Data:** `yfinance`
- **Visualization:** `matplotlib` (Object-oriented API)

