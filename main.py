import yfinance as yf
import pandas as pd
import numpy as np

def fetch_market_data(tickers: list[str], period: str = '2y') -> pd.DataFrame:
    """
    Fetches historical adjusted closing prices and handles missing values.
    Uses forward-filling to account for non-trading days across different exchanges.
    """
    df = yf.download(tickers, period=period)['Close']
    df = df.ffill().dropna()
    return df

def calculate_portfolio_metrics(prices: pd.DataFrame) -> tuple:
    """
    Calculates annualized expected returns and the covariance matrix 
    based on daily log or simple returns. Assumes 252 trading days.
    """
    returns = prices.pct_change().dropna()
    
    mean_returns = returns.mean() * 252
    cov_matrix = returns.cov() * 252
    
    return returns, mean_returns, cov_matrix

if __name__ == "__main__":
    # Test execution
    sample_tickers = ['ALV.DE', 'DBK.DE', 'SAP.DE', 'SIE.DE']
    data = fetch_market_data(sample_tickers)
    ret, mu, cov = calculate_portfolio_metrics(data)
    print("Market data and metrics successfully initialized.")